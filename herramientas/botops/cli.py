"""CLI de controles. Uso desde la raíz del repositorio:

  python herramientas/botops/cli.py permitir <cliente> <operacion> [--recurso R]
  python herramientas/botops/cli.py endpoint <cliente> <METODO> <ruta>   (p. ej. accounts/me)
  python herramientas/botops/cli.py redactar < texto.txt
  python herramientas/botops/cli.py traspaso guardar < traspaso.json   (ADR 0011)
  python herramientas/botops/cli.py traspaso inicio | auto
  python herramientas/botops/cli.py router "<pedido en lenguaje natural>"   (ADR 0013)
  python herramientas/botops/cli.py supervisor <accion> [...]   (ADR 0015; ver «supervisor -h»)

Código de salida 0 = permitido, 1 = bloqueado, 2 = error de uso.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from botops.aislamiento import cargar_politica  # noqa: E402
from botops.conector_lucidbot import ConectorLucidBot  # noqa: E402
from botops.politica import permitir  # noqa: E402
from botops.redaccion import redactar  # noqa: E402
from botops import aviso_correo, router, supervisor, traspaso  # noqa: E402


_SUPERVISOR_AYUDA = """Acciones (estado en tareas/supervisor/estado.json):
  estado | cola | presupuesto | resumen [RONDA]
  ronda-iniciar "<autorización de la persona>" [--inicio ISO] | ronda-cerrar
  corregir-inicio RONDA ISO MOTIVO | reabrir ID MOTIVO
  crear < tarea.json | decision < decision.json | corregir-decision H < cambios.json
  iniciar ID | entregar ID EVIDENCIA... | aprobar ID --evaluador X [--hallazgo T]
  fallar ID --evaluador X --hallazgo T | bloquear-tecnico ID MOTIVO | bloquear-humano ID H
  desbloquear ID EVIDENCIA_NUEVA | cancelar ID MOTIVO | verificar ID NOTA
  responder "H1: opción A; H2: pendiente" | reanudar
  aviso RONDA | conciliar-aviso RONDA enviado|no_enviado|incierto --quien X --evidencia T
  reenviar-aviso RONDA --quien X --motivo T [--acepto-duplicado]   (P29: solo con la decisión de la persona)
  confirmar-recepcion RONDA --quien X --evidencia T   (la persona vio el aviso en su bandeja)"""

_SUPERVISOR = {
    "iniciar": lambda s, a, o: s.iniciar(*a),
    "entregar": lambda s, a, o: s.entregar(a[0], a[1:]),
    "aprobar": lambda s, a, o: s.evaluar(a[0], True, o.evaluador, o.hallazgo),
    "fallar": lambda s, a, o: s.evaluar(a[0], False, o.evaluador, o.hallazgo),
    "bloquear-tecnico": lambda s, a, o: s.bloquear_tecnico(a[0], " ".join(a[1:])),
    "bloquear-humano": lambda s, a, o: s.bloquear_humano(*a),
    "desbloquear": lambda s, a, o: s.desbloquear_tecnico(a[0], " ".join(a[1:])),
    "cancelar": lambda s, a, o: s.cancelar(a[0], " ".join(a[1:])),
    "verificar": lambda s, a, o: s.verificar_efectos(a[0], " ".join(a[1:])),
    "crear": lambda s, a, o: s.crear(**json.loads(sys.stdin.read())),
    "decision": lambda s, a, o: s.nueva_decision(**json.loads(sys.stdin.read())),
    "corregir-decision": lambda s, a, o: s.corregir_decision(a[0], **json.loads(sys.stdin.read())),
    "responder": lambda s, a, o: s.responder(" ".join(a)),
    "reanudar": lambda s, a, o: s.reanudar(),
    "ronda-iniciar": lambda s, a, o: s.iniciar_ronda(" ".join(a), o.inicio),
    "corregir-inicio": lambda s, a, o: s.corregir_inicio(a[0], a[1], " ".join(a[2:])),
    "reabrir": lambda s, a, o: s.reabrir_evaluacion(a[0], " ".join(a[1:])),
    "presupuesto": lambda s, a, o: s.presupuesto(),
    "cola": lambda s, a, o: [{k: t[k] for k in ("id", "estado", "objetivo", "intentos", "evaluaciones_fallidas",
                                                "decisiones", "siguiente_accion")} for t in s.d["tareas"].values()],
    "estado": lambda s, a, o: s.informe_inicio(),
    "resumen": lambda s, a, o: s.resumen(a[0] if a else None),
    "aviso": lambda s, a, o: s.d["avisos"].get(a[0]) or f"sin aviso registrado para {a[0]}",
    "conciliar-aviso": lambda s, a, o: s.conciliar_aviso(a[0], a[1], o.quien, o.evidencia),
    "reenviar-aviso": lambda s, a, o: s.reenviar_aviso(a[0], o.quien, o.motivo, o.acepto_duplicado),
    "confirmar-recepcion": lambda s, a, o: s.confirmar_recepcion(a[0], o.quien, o.evidencia),
}

# Qué se informa en la terminal tras el aviso de cierre; el resumen ya está guardado en local.
_TEXTO_AVISO = {
    "enviado": "aceptado por el servidor (aceptado no es entregado; la recepción la confirma la persona)",
    "no_configurado": "no sale: correo no configurado o interruptor apagado; el resumen queda solo en local",
    "verificar": "RESULTADO INCIERTO: no se reenvía; lo concilia Henry (docs/propuestas/aviso-correo.md §7)",
}


def _supervisor(args) -> int:
    try:
        with supervisor.Supervisor.abrir() as s:
            if args.accion == "ronda-cerrar":
                r = s.cerrar_ronda()
                ruta = s.escribir_resumen(r["id"])
                try:
                    aviso = aviso_correo.avisar_cierre(s, r["id"])  # autorización continua de Henry (2026-10-25)
                    texto = _TEXTO_AVISO.get(aviso["estado"], "EL CORREO NO SALIÓ: el resumen queda solo en local; "
                                             f"ver «supervisor aviso {r['id']}»; otro intento solo con decisión de la persona")
                except supervisor.ErrorSupervisor as e:  # la ronda queda cerrada y su resumen en local
                    aviso, texto = {"estado": "no_enviado"}, f"EL CORREO NO SALIÓ ({e}): el resumen queda solo en local"
                print(s.resumen(r["id"]))
                print(f"Resumen: {ruta.relative_to(s.raiz).as_posix()} · aviso: {aviso['estado']} · {texto}")
                return 0
            res = _SUPERVISOR[args.accion](s, args.args, args)
    except (supervisor.ErrorSupervisor, TypeError, ValueError, IndexError, json.JSONDecodeError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    if isinstance(res, dict) and "id" in res and "historial" in res and "intentos" in res:  # una tarea: solo lo esencial
        res = {k: res[k] for k in ("id", "estado", "intentos", "evaluaciones_fallidas", "motivo_bloqueo")}
    print(res if isinstance(res, str) else json.dumps(res, ensure_ascii=False, indent=1))
    return 0


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # consola de Windows (cp1252)
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")  # los JSON de entrada vienen en UTF-8, no en cp1252
    p = argparse.ArgumentParser(prog="botops")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("permitir")
    a.add_argument("cliente")
    a.add_argument("operacion")
    a.add_argument("--recurso")
    e = sub.add_parser("endpoint")
    e.add_argument("cliente")
    e.add_argument("metodo")
    e.add_argument("ruta")
    sub.add_parser("redactar")
    cr = sub.add_parser("credenciales", help="presencia y formato de las credenciales de un cliente, sin valores")
    cr.add_argument("cliente")
    tr = sub.add_parser("traspaso")
    tr.add_argument("accion", choices=["guardar", "inicio", "auto"])
    ro = sub.add_parser("router")
    ro.add_argument("pedido", nargs="+")
    su = sub.add_parser("supervisor", description=_SUPERVISOR_AYUDA,
                        formatter_class=argparse.RawDescriptionHelpFormatter)
    su.add_argument("accion", choices=sorted([*_SUPERVISOR, "ronda-cerrar"]))
    su.add_argument("args", nargs="*")
    su.add_argument("--evaluador", default="")
    su.add_argument("--hallazgo", default="")
    su.add_argument("--inicio", default=None)
    su.add_argument("--quien", default="")
    su.add_argument("--evidencia", default="")
    su.add_argument("--motivo", default="")
    su.add_argument("--acepto-duplicado", action="store_true")
    args = p.parse_args(argv)

    if args.cmd == "supervisor":
        return _supervisor(args)

    if args.cmd == "credenciales":
        from botops import secretos
        print(json.dumps(secretos.estado_credenciales(args.cliente), ensure_ascii=False, indent=1))
        return 0

    if args.cmd == "router":
        print(json.dumps(router.enrutar(" ".join(args.pedido)).a_dict(), ensure_ascii=False, indent=2))
        return 0

    if args.cmd == "traspaso":
        if args.accion == "inicio":
            print(traspaso.informe_inicio())
            return 0
        if args.accion == "auto":
            ruta = traspaso.auto(motivo="manual-cli")
            print(f"Guardado: {ruta}" if ruta else "Sin cambios desde el último guardado automático")
            return 0
        try:
            ruta = traspaso.guardar(json.loads(sys.stdin.read()))
        except (traspaso.ErrorTraspaso, json.JSONDecodeError) as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 2
        print(f"Guardado: {ruta.relative_to(traspaso.RAIZ).as_posix()}")
        print("Git: " + traspaso.leer(ruta)["git"]["sincronizacion"])
        return 0

    if args.cmd == "redactar":
        sys.stdout.write(redactar(sys.stdin.read()))
        return 0
    try:
        politica = cargar_politica(args.cliente)
    except FileNotFoundError:
        # Sin política no hay nada autorizado: se bloquea con un motivo legible, no con una traza.
        print(f"BLOQUEADO: el cliente '{args.cliente}' no tiene politica.json (la crea una persona)")
        return 1
    if args.cmd == "permitir":
        d = permitir(politica, args.operacion, args.recurso)
    else:
        # Se admite la ruta sin "/" inicial (Git Bash convierte "/x" en una ruta de Windows).
        d = ConectorLucidBot(politica).autorizar(args.metodo, "/" + args.ruta.lstrip("/"))
    print(("PERMITIDO: " if d else "BLOQUEADO: ") + d.motivo)
    return 0 if d else 1


if __name__ == "__main__":
    sys.exit(main())
