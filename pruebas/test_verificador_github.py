"""Pruebas del prototipo local del verificador de la ruta A (diseño §3-§6, §9, §16).

Solo datos sintéticos y `ClienteGitHubSimulado`: sin red, sin API real de GitHub, sin tokens.
Demuestran la lógica, no la seguridad (límite 0 de ADR 0016). P14 sigue abierto.

Los datos sintéticos se generan aquí (`construir()`) y no en `pruebas/datos-sinteticos/github/`:
los SHA-1 de blob, los SHA-256 y la solicitud canónica se derivan de los bytes de cada caso, y la tarea
T-20261029-24 solo autorizaba crear este archivo y el módulo. Si se quieren fijos, se exportan con
`construir()` en una tarea posterior.
"""
import base64
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import base  # noqa: F401 - prepara sys.path
from botops import aprobacion as ap
from botops import verificador_github as vg

REPO, MAQUINA, HENRY, AJENO = 1001, 2002, 3003, 4004
PR = 7
HEAD = "a" * 40
COMMIT_APROBADO = "c" * 40
CLIENTE, ACCION = "cliente-alfa", "publicar_prompt"
NONCE = "0123456789abcdef0123456789abcdef"
NONCE_2 = "fedcba9876543210fedcba9876543210"
EMITIDA = datetime(2026, 10, 29, 12, 0, 0, tzinfo=timezone.utc)
REVISADA = "2026-10-29T12:10:00Z"
AHORA = datetime(2026, 10, 29, 12, 20, 0, tzinfo=timezone.utc)
ARTEFACTO = b'{"prompt": "texto sintetico de prueba", "version": 2}\n'


def _rev(rid, usuario, estado="APPROVED", commit=HEAD, enviada=REVISADA):
    return {"id": rid, "user": {"id": usuario}, "state": estado, "commit_id": commit, "submitted_at": enviada}


def _blob(datos: bytes, sha=None):
    return {"sha": sha or vg.git_sha1_blob(datos), "size": len(datos), "encoding": "base64",
            "content": base64.b64encode(datos).decode("ascii")}


def construir(*, artefacto=ARTEFACTO, solicitud=None, cliente_ruta=CLIENTE, nonce=NONCE,
              modo="100644", tipo="blob", revisiones=None):
    if solicitud is None:
        solicitud = ap.crear_solicitud(CLIENTE, ACCION, artefacto, "henry", EMITIDA, "sintetica", nonce=nonce)
    carpeta = f"clientes/{cliente_ruta}/versiones/solicitudes/{nonce}/"
    sha_s, sha_a = vg.git_sha1_blob(solicitud), vg.git_sha1_blob(artefacto)
    if revisiones is None:  # la revisión decisiva está en la segunda página
        revisiones = [[_rev(1, MAQUINA, "COMMENTED"), _rev(2, AJENO, "COMMENTED")], [_rev(50, HENRY)]]
    return {
        "pulls": {PR: {"number": PR, "state": "open", "merged": False, "user": {"id": MAQUINA},
                       "base": {"ref": "main", "repo": {"id": REPO}},
                       "head": {"sha": HEAD, "ref": "solicitud/x", "repo": {"id": 9009, "owner": {"id": MAQUINA}}}}},
        "reviews": {PR: revisiones},
        "files": {PR: [[{"filename": carpeta + "solicitud.json", "status": "added", "sha": sha_s},
                        {"filename": carpeta + "artefacto", "status": "added", "sha": sha_a}]]},
        "trees": {HEAD: {"sha": "b" * 40, "truncated": False, "tree": [
            {"path": "clientes", "mode": "040000", "type": "tree", "sha": "d" * 40},
            {"path": carpeta + "solicitud.json", "mode": "100644", "type": "blob", "sha": sha_s, "size": len(solicitud)},
            {"path": carpeta + "artefacto", "mode": modo, "type": tipo, "sha": sha_a, "size": len(artefacto)}]}},
        "blobs": {sha_s: _blob(solicitud), sha_a: _blob(artefacto)},
    }


def _entrada(datos, nombre):
    return next(e for e in datos["trees"][HEAD]["tree"] if e["path"].endswith(nombre))


class BaseVerificador(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        raiz = Path(self._tmp.name)
        self.instalada, self.consumos = raiz / "instalada", raiz / "consumos"
        self.instalada.mkdir()
        (self.instalada / "verificador.py").write_text("# paquete sintetico\n", encoding="utf-8")
        (self.instalada / vg.ARCHIVO_COMMIT).write_text(COMMIT_APROBADO + "\n", encoding="ascii")
        self.config_dict = {
            "habilitado": True, "variante": "A1", "repositorio_id": REPO, "cuenta_maquina_id": MAQUINA,
            "aprobadores_github": {"henry": HENRY},
            "politica": {CLIENTE: {"aprobadores": ["henry"], "acciones": [ACCION]}},
            "rama_base": "main", "vigencia_predeterminada_horas": 1, "vigencia_maxima_horas": 24,
            "commit_aprobado": COMMIT_APROBADO, "sha256_paquete": vg.sha256_paquete(self.instalada),
        }

    def tearDown(self):
        self._tmp.cleanup()

    def verificar(self, datos, *, cliente=CLIENTE, accion=ACCION, ahora=AHORA, fecha_github=None,
                  config=None, antes_de_leer=None):
        cfg = config or vg.ConfigVerificador.desde_dict(self.config_dict)
        return vg.verificar(PR, cliente, accion, config=cfg,
                            github=vg.ClienteGitHubSimulado(datos, antes_de_leer),
                            consumos=self.consumos, raiz_instalada=self.instalada, ahora=ahora,
                            fecha_github=fecha_github or ahora)

    def rechaza(self, datos, paso=None, **kw):
        r = self.verificar(datos, **kw)
        self.assertFalse(r.valida, "debía rechazarse")
        self.assertIsNone(r.artefacto)
        if paso:
            self.assertEqual(r.paso, paso, r.motivo)
        return r


class CasoValido(BaseVerificador):
    def test_valido_pasa_una_sola_vez(self):
        datos = construir()
        r = self.verificar(datos)
        self.assertTrue(r.valida, r.motivo)
        self.assertEqual(r.artefacto, ARTEFACTO)
        self.assertEqual(r.registro["revision_id"], 50)
        self.assertTrue((self.consumos / f"{NONCE}.json").is_file())
        self.assertTrue((self.consumos / "revision-50").is_file())
        r2 = self.verificar(datos)
        self.assertFalse(r2.valida)
        self.assertEqual(r2.paso, "5-final")

    def test_no_escribe_fuera_de_consumos(self):
        self.verificar(construir())
        self.assertEqual(sorted(p.name for p in self.consumos.iterdir()), sorted([f"{NONCE}.json", "revision-50"]))


class RechazosPR(BaseVerificador):
    def test_pr_cerrado_o_fusionado(self):
        for cambio in ({"state": "closed"}, {"merged": True}, {"state": "closed", "merged": True}):
            with self.subTest(cambio=cambio):
                datos = construir()
                datos["pulls"][PR].update(cambio)
                self.rechaza(datos, "1-pr")

    def test_repositorio_rama_o_autor_distintos(self):
        cambios = [("base", {"ref": "dev", "repo": {"id": REPO}}), ("base", {"ref": "main", "repo": {"id": 5}}),
                   ("user", {"id": AJENO}), ("user", {"id": HENRY}),
                   ("head", {"sha": HEAD, "repo": {"id": 9, "owner": {"id": AJENO}}})]
        for clave, valor in cambios:
            with self.subTest(clave=clave, valor=valor):
                datos = construir()
                datos["pulls"][PR][clave] = valor
                self.rechaza(datos, "1-pr")


class RechazosRevisiones(BaseVerificador):
    def test_revisor_ajeno(self):
        self.rechaza(construir(revisiones=[[_rev(60, AJENO)]]), "2-revisiones")

    def test_autor_se_aprueba_a_si_mismo(self):
        self.rechaza(construir(revisiones=[[_rev(61, MAQUINA)]]), "2-revisiones")

    def test_estado_posterior_no_aprobado(self):
        for estado in ("COMMENTED", "DISMISSED", "CHANGES_REQUESTED"):
            with self.subTest(estado=estado):
                revs = [[_rev(50, HENRY)], [_rev(51, HENRY, estado, enviada="2026-10-29T12:12:00Z")]]
                self.rechaza(construir(revisiones=revs), "2-revisiones")

    def test_aprobacion_descartada(self):
        self.rechaza(construir(revisiones=[[_rev(50, HENRY, "DISMISSED")]]), "2-revisiones")

    def test_commit_id_distinto_del_head(self):
        self.rechaza(construir(revisiones=[[_rev(50, HENRY, commit="e" * 40)]]), "2-revisiones")

    def test_revision_fuera_de_ventana(self):
        for enviada in ("2026-10-29T11:57:00Z", "2026-10-29T13:00:01Z"):
            with self.subTest(enviada=enviada):
                ahora = AHORA if enviada < "2026-10-29T12:30" else EMITIDA + timedelta(minutes=59, seconds=30)
                self.rechaza(construir(revisiones=[[_rev(50, HENRY, enviada=enviada)]]), "4-contenido", ahora=ahora)

    def test_cambio_entre_lectura_y_comprobacion_final(self):
        datos = construir()
        lecturas = {"reviews": 0}

        def descartar(metodo, args):
            if metodo == "reviews" and args[1] == 1:
                lecturas["reviews"] += 1
                if lecturas["reviews"] == 2:  # segunda pasada = comprobación final
                    datos["reviews"][PR][1][0]["state"] = "DISMISSED"
        self.rechaza(datos, "5-final", antes_de_leer=descartar)
        self.assertFalse((self.consumos / f"{NONCE}.json").exists())


class RechazosArchivos(BaseVerificador):
    def test_archivo_de_mas(self):
        datos = construir()
        datos["files"][PR][0].append({"filename": f"clientes/{CLIENTE}/versiones/solicitudes/{NONCE}/otro",
                                      "status": "added", "sha": "f" * 40})
        self.rechaza(datos, "3-archivos")

    def test_archivo_de_menos(self):
        datos = construir()
        datos["files"][PR][0].pop()
        self.rechaza(datos, "3-archivos")

    def test_modificado_o_renombrado(self):
        for cambio in ({"status": "modified"}, {"status": "renamed", "previous_filename": "x"}):
            with self.subTest(cambio=cambio):
                datos = construir()
                datos["files"][PR][0][1].update(cambio)
                self.rechaza(datos, "3-archivos")

    def test_cliente_de_la_ruta_distinto_del_json(self):
        self.config_dict["politica"]["cliente-beta"] = {"aprobadores": ["henry"], "acciones": [ACCION]}
        self.rechaza(construir(cliente_ruta="cliente-beta"), "4-contenido", cliente="cliente-beta")

    def test_cliente_de_la_ruta_distinto_de_la_ejecucion(self):
        self.config_dict["politica"]["cliente-beta"] = {"aprobadores": ["henry"], "acciones": [ACCION]}
        self.rechaza(construir(), "3-archivos", cliente="cliente-beta")

    def test_nonce_de_la_ruta_distinto_del_json(self):
        sol = ap.crear_solicitud(CLIENTE, ACCION, ARTEFACTO, "henry", EMITIDA, "", nonce=NONCE_2)
        self.rechaza(construir(solicitud=sol), "4-contenido")


class RechazosContenido(BaseVerificador):
    def test_symlink_y_submodulo(self):
        for modo, tipo in (("120000", "blob"), ("160000", "commit"), ("100755", "blob")):
            with self.subTest(modo=modo):
                self.rechaza(construir(modo=modo, tipo=tipo), "4-contenido")

    def test_blob_con_sha1_que_no_coincide(self):
        datos = construir()
        e = _entrada(datos, "artefacto")
        otro = ARTEFACTO.replace(b"2", b"3")
        datos["blobs"][e["sha"]] = _blob(otro, sha=e["sha"])
        self.rechaza(datos, "4-contenido")

    def test_artefacto_binario_o_con_nul(self):
        for art in (b"texto\x00con nul\n", b"\xff\xfe\x00binario", b"\xc3\x28 utf8 invalido"):
            with self.subTest(art=art):
                self.rechaza(construir(artefacto=art), "4-contenido")

    def test_artefacto_demasiado_grande(self):
        self.rechaza(construir(artefacto=b"a" * (vg.MAX_ARTEFACTO + 1)), "4-contenido")

    def test_artefacto_en_el_limite_pasa(self):
        self.assertTrue(self.verificar(construir(artefacto=b"a" * vg.MAX_ARTEFACTO)).valida)

    def test_hash_alterado(self):
        sol = ap.crear_solicitud(CLIENTE, ACCION, b"otro artefacto", "henry", EMITIDA, "", nonce=NONCE)
        self.rechaza(construir(solicitud=sol), "4-contenido")

    def test_forma_no_canonica(self):
        sol = ap.crear_solicitud(CLIENTE, ACCION, ARTEFACTO, "henry", EMITIDA, "", nonce=NONCE)
        d = json.loads(sol)
        self.rechaza(construir(solicitud=(json.dumps(d, indent=1) + "\n").encode()), "4-contenido")

    def test_accion_del_json_distinta(self):
        self.config_dict["politica"][CLIENTE]["acciones"].append("otra_accion")
        self.rechaza(construir(), "4-contenido", accion="otra_accion")

    def test_arbol_truncado(self):
        datos = construir()
        datos["trees"][HEAD]["truncated"] = True
        self.rechaza(datos, "4-contenido")


class RechazosVigenciaYConsumo(BaseVerificador):
    def test_solicitud_vencida(self):
        self.rechaza(construir(), "4-contenido", ahora=EMITIDA + timedelta(hours=1))

    def test_vigencia_mayor_que_la_configurada(self):
        self.config_dict["vigencia_maxima_horas"] = 1
        sol = ap.crear_solicitud(CLIENTE, ACCION, ARTEFACTO, "henry", EMITIDA, "", timedelta(hours=2), nonce=NONCE)
        self.rechaza(construir(solicitud=sol), "4-contenido")

    def test_restauracion_del_registro(self):
        self.config_dict["restaurado_en"] = "2026-10-29T12:05:00Z"
        self.rechaza(construir(), "4-contenido")

    def test_nonce_repetido(self):
        self.assertTrue(self.verificar(construir()).valida)
        self.rechaza(construir(revisiones=[[_rev(77, HENRY)]]), "5-final")
        self.assertFalse((self.consumos / "revision-77").exists(), "un nonce usado no debe quemar la revisión")

    def test_revision_repetida(self):
        self.assertTrue(self.verificar(construir()).valida)
        self.rechaza(construir(nonce=NONCE_2), "5-final")
        self.assertFalse((self.consumos / f"{NONCE_2}.json").exists())

    def test_reloj_desincronizado(self):
        self.rechaza(construir(), "0-arranque", fecha_github=AHORA + timedelta(minutes=3))


class RechazosArranque(BaseVerificador):
    def test_habilitado_falso(self):
        self.config_dict["habilitado"] = False
        self.rechaza(construir(), "0-arranque")

    def test_manifiesto_distinto(self):
        (self.instalada / "verificador.py").write_text("# alterado\n", encoding="utf-8")
        self.rechaza(construir(), "0-arranque")

    def test_archivo_anadido_a_lo_instalado(self):
        (self.instalada / "extra.py").write_text("x = 1\n", encoding="utf-8")
        self.rechaza(construir(), "0-arranque")

    def test_commit_distinto(self):
        self.config_dict["commit_aprobado"] = "9" * 40
        self.rechaza(construir(), "0-arranque")

    def test_accion_o_cliente_sin_politica(self):
        self.rechaza(construir(), "0-arranque", accion="borrar_todo")
        self.rechaza(construir(), "0-arranque", cliente="cliente-beta")

    def test_excepcion_del_cliente_falla_cerrado(self):
        datos = construir()
        del datos["blobs"][_entrada(datos, "artefacto")["sha"]]
        r = self.rechaza(datos)
        self.assertEqual(r.paso, "excepcion")


class Configuracion(BaseVerificador):
    def test_carga_desde_json(self):
        ruta = Path(self._tmp.name, "config.json")
        ruta.write_text(json.dumps(self.config_dict), encoding="utf-8")
        cfg = vg.ConfigVerificador.desde_json(ruta)
        self.assertEqual(cfg.aprobadores_github, {"henry": HENRY})
        self.assertEqual((cfg.vigencia_predeterminada_horas, cfg.vigencia_maxima_horas), (1, 24))

    def test_json_con_clave_duplicada(self):
        ruta = Path(self._tmp.name, "config.json")
        ruta.write_text('{"habilitado": false, "habilitado": true}', encoding="utf-8")
        with self.assertRaises(vg.ErrorConfig):
            vg.ConfigVerificador.desde_json(ruta)

    def test_configuraciones_invalidas(self):
        malas = [("vigencia_maxima_horas", 25), ("vigencia_predeterminada_horas", 0), ("habilitado", 1),
                 ("aprobadores_github", {"henry": MAQUINA}), ("repositorio_id", True), ("variante", "A2"),
                 ("commit_aprobado", "corto"), ("sha256_paquete", "X" * 64), ("desconocida", 1)]
        for clave, valor in malas:
            with self.subTest(clave=clave):
                d = dict(self.config_dict, **{clave: valor})
                with self.assertRaises(vg.ErrorConfig):
                    vg.ConfigVerificador.desde_dict(d)

    def test_sin_cliente_http_real(self):
        fuente = Path(vg.__file__).read_text(encoding="utf-8")
        for prohibido in ("urllib", "http.client", "socket", "requests", "api.github.com"):
            self.assertNotIn(prohibido, fuente)


class CorreccionesEvaluacion(BaseVerificador):
    """Casos añadidos tras la evaluación independiente (NO APROBADO) de T-20261029-24."""

    def test_orden_invertido_cuenta_el_id_mayor(self):
        # CHANGES_REQUESTED (id 51, posterior) aparece ANTES que APPROVED (id 50) en la respuesta.
        revs = [[_rev(51, HENRY, "CHANGES_REQUESTED", enviada="2026-10-29T12:12:00Z")], [_rev(50, HENRY)]]
        self.rechaza(construir(revisiones=revs), "2-revisiones")

    def test_ids_y_fechas_en_orden_distinto(self):
        revs = [[_rev(50, HENRY, "COMMENTED", enviada="2026-10-29T12:15:00Z"), _rev(51, HENRY)]]
        self.rechaza(construir(revisiones=revs), "2-revisiones")

    def test_id_de_revision_repetido(self):
        revs = [[_rev(50, HENRY, "COMMENTED", enviada="2026-10-29T12:05:00Z"), _rev(50, HENRY)]]
        self.rechaza(construir(revisiones=revs), "2-revisiones")

    def test_config_construida_directamente_se_valida(self):
        cfg = vg.ConfigVerificador.desde_dict(self.config_dict)
        for cambio in ({"vigencia_maxima_horas": 1000}, {"habilitado": "si"}, {"cuenta_maquina_id": HENRY},
                       {"politica": {CLIENTE: {"aprobadores": ["henry"], "acciones": [ACCION]}}}):
            with self.subTest(cambio=cambio), self.assertRaises(vg.ErrorConfig):
                vg.ConfigVerificador(**{**cfg.__dict__, **cambio})

    def test_vigencia_limitada_tambien_por_aprobacion(self):
        cfg = vg.ConfigVerificador.desde_dict(self.config_dict)
        object.__setattr__(cfg, "vigencia_maxima_horas", 1000)  # salta la validación a propósito
        self.assertEqual(cfg.vigencia_maxima, ap.VIGENCIA_MAXIMA)
        d = json.loads(ap.crear_solicitud(CLIENTE, ACCION, ARTEFACTO, "henry", EMITIDA, "", nonce=NONCE))
        d["vence_en"] = "2026-10-31T12:00:00Z"  # 48 h
        self.rechaza(construir(solicitud=ap.canonico(d) + b"\n"), "4-contenido", config=cfg)

    def test_head_cambia_antes_de_la_comprobacion_final(self):
        datos, n = construir(), {"pull": 0}

        def cambiar(metodo, args):
            if metodo == "pull":
                n["pull"] += 1
                if n["pull"] == 2:
                    datos["pulls"][PR]["head"]["sha"] = "e" * 40
        self.rechaza(datos, "5-final", antes_de_leer=cambiar)

    def test_revision_decisiva_cambia_antes_de_la_comprobacion_final(self):
        datos, n = construir(), {"reviews": 0}

        def nueva(metodo, args):
            if metodo == "reviews" and args[1] == 1:
                n["reviews"] += 1
                if n["reviews"] == 2:
                    datos["reviews"][PR][1].append(_rev(52, HENRY, enviada="2026-10-29T12:15:00Z"))
        self.rechaza(datos, "5-final", antes_de_leer=nueva)

    def test_demasiadas_paginas(self):
        paginas = [[_rev(50, HENRY)]] + [[_rev(100 + i, AJENO, "COMMENTED")] for i in range(vg.MAX_PAGINAS)]
        self.rechaza(construir(revisiones=paginas), "2-revisiones")

    def test_paginas_justas_pasan(self):
        paginas = [[_rev(50, HENRY)]] + [[_rev(100 + i, AJENO, "COMMENTED")] for i in range(vg.MAX_PAGINAS - 1)]
        self.assertTrue(self.verificar(construir(revisiones=paginas)).valida)

    def test_aun_no_vigente(self):
        ahora = EMITIDA - timedelta(minutes=3)
        revs = [[_rev(50, HENRY, enviada="2026-10-29T11:59:00Z")]]
        self.rechaza(construir(revisiones=revs), "4-contenido", ahora=ahora)

    def test_sha_del_arbol_distinto_del_de_la_lista(self):
        datos = construir()
        datos["files"][PR][0][1]["sha"] = "f" * 40
        self.rechaza(datos, "4-contenido")

    def test_archivos_en_varias_paginas(self):
        datos = construir()
        a, b = datos["files"][PR][0]
        datos["files"][PR] = [[a], [b]]
        self.assertTrue(self.verificar(datos).valida)

    def test_tolerancia_de_la_ventana(self):
        revs = [[_rev(50, HENRY, enviada="2026-10-29T11:59:00Z")]]
        self.assertTrue(self.verificar(construir(revisiones=revs)).valida)

    def test_revision_posterior_a_ahora(self):
        revs = [[_rev(50, HENRY, enviada="2026-10-29T12:30:00Z")]]
        self.rechaza(construir(revisiones=revs), "4-contenido")

    def test_orden_invertido_con_aprobacion_mas_reciente_pasa(self):
        revs = [[_rev(51, HENRY, enviada="2026-10-29T12:12:00Z"), _rev(50, HENRY, "COMMENTED")]]
        self.assertTrue(self.verificar(construir(revisiones=revs)).valida)

    def test_aprobador_del_json_no_es_quien_aprobo(self):
        self.config_dict["aprobadores_github"]["ana"] = 5005
        self.config_dict["politica"][CLIENTE]["aprobadores"].append("ana")
        sol = ap.crear_solicitud(CLIENTE, ACCION, ARTEFACTO, "ana", EMITIDA, "", nonce=NONCE)
        self.rechaza(construir(solicitud=sol), "4-contenido")

    def test_tamano_del_arbol_distinto_del_blob(self):
        datos = construir()
        _entrada(datos, "artefacto")["size"] -= 1
        self.rechaza(datos, "4-contenido")

    def test_autor_nunca_cuenta_como_revisor(self):
        cfg = vg.ConfigVerificador.desde_dict(self.config_dict)
        object.__setattr__(cfg, "aprobadores_github", {"henry": MAQUINA})  # salta la validación a propósito
        self.rechaza(construir(revisiones=[[_rev(50, MAQUINA)]]), "2-revisiones", config=cfg)

    def test_added_con_previous_filename(self):
        datos = construir()
        datos["files"][PR][0][1]["previous_filename"] = "otro"
        self.rechaza(datos, "3-archivos")

    def test_pr_cambia_antes_de_la_comprobacion_final(self):
        cambios = [("user", {"id": AJENO}), ("head", {"sha": HEAD, "repo": {"id": 9, "owner": {"id": AJENO}}}),
                   ("state", "closed"), ("merged", True)]
        for clave, valor in cambios:
            with self.subTest(clave=clave):
                datos, n = construir(), {"pull": 0}

                def cambiar(metodo, args, datos=datos, n=n, clave=clave, valor=valor):
                    if metodo == "pull":
                        n["pull"] += 1
                        if n["pull"] == 2:
                            datos["pulls"][PR][clave] = valor
                self.rechaza(datos, "5-final", antes_de_leer=cambiar)
                self.assertFalse((self.consumos / f"{NONCE}.json").exists())

    def test_manifiesto_rechaza_symlink(self):
        (self.instalada / "enlace").write_text("x\n", encoding="utf-8")
        with mock.patch.object(vg.Path, "is_symlink", lambda self: self.name == "enlace"), \
                self.assertRaises(ValueError):
            vg.manifiesto(self.instalada)

    def test_manifiesto_rechaza_archivo_especial(self):
        (self.instalada / "especial").write_text("x\n", encoding="utf-8")
        original = vg.Path.is_file
        with mock.patch.object(vg.Path, "is_file", lambda self: self.name != "especial" and original(self)), \
                self.assertRaises(ValueError):
            vg.manifiesto(self.instalada)

    def test_manifiesto_cuenta_carpetas_vacias(self):
        (self.instalada / "vacia").mkdir()
        self.rechaza(construir(), "0-arranque")

    def test_manifiesto_falla_ante_error_al_recorrer(self):
        def walk_con_error(raiz, followlinks=False, onerror=None):
            onerror(PermissionError("sintetico"))
            yield from ()
        with mock.patch.object(vg.os, "walk", walk_con_error):
            self.rechaza(construir(), "0-arranque")


class Mutaciones(BaseVerificador):
    """Desactivar cada comprobación (con mock) debe hacer que un ataque pase: la comprobación no sobra."""

    def _ataque_pasa_con_mutacion(self, objetivo, datos, **kw):
        self.rechaza(datos, **kw)
        with mock.patch.object(vg, objetivo, lambda *a, **k: True):
            r = self.verificar(datos, **kw)
        self.assertTrue(r.valida, f"la mutación de {objetivo} no cambió el resultado: {r.motivo}")

    def test_mutacion_modo(self):
        self._ataque_pasa_con_mutacion("_modo_permitido", construir(modo="120000"))

    def test_mutacion_sha1_blob(self):
        datos = construir()
        e = _entrada(datos, "artefacto")
        datos["blobs"][e["sha"]] = _blob(ARTEFACTO.replace(b"2", b"3"), sha=e["sha"])
        sol = ap.crear_solicitud(CLIENTE, ACCION, ARTEFACTO.replace(b"2", b"3"), "henry", EMITIDA, "", nonce=NONCE)
        s = _entrada(datos, "solicitud.json")
        datos["blobs"][s["sha"]] = _blob(sol, sha=s["sha"])
        s["size"] = len(sol)
        self._ataque_pasa_con_mutacion("_blob_integro", datos)

    def test_mutacion_texto(self):
        self._ataque_pasa_con_mutacion("_texto_permitido", construir(artefacto=b"bin\x00ario"))

    def test_mutacion_estado_revision(self):
        revs = [[_rev(50, HENRY), _rev(51, HENRY, "CHANGES_REQUESTED", enviada="2026-10-29T12:12:00Z")]]
        self._ataque_pasa_con_mutacion("_es_aprobacion_vigente", construir(revisiones=revs))

    def test_mutacion_manifiesto(self):
        (self.instalada / "verificador.py").write_text("# alterado\n", encoding="utf-8")
        self._ataque_pasa_con_mutacion("_manifiesto_coincide", construir())

    def test_mutacion_consumo(self):
        datos = construir()
        self.assertTrue(self.verificar(datos).valida)
        with mock.patch.object(vg, "_consumir_exclusivo", lambda *a: True), \
                mock.patch.object(vg.Path, "exists", lambda self: False):
            self.assertTrue(self.verificar(datos).valida, "sin consumo exclusivo el nonce se reutilizaría")


if __name__ == "__main__":
    unittest.main()
