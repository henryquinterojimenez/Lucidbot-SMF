"""Pruebas de la aprobación humana verificable (ADR 0016).

Usan claves de PRUEBA efímeras, sin frase, generadas con ssh-keygen en un directorio temporal.
Nunca se usa una clave real. Si ssh-keygen no existe, se saltan (skip explícito).
"""
import json
import os
import subprocess
import tempfile
import threading
import unittest
from unittest import mock
from datetime import datetime, timedelta, timezone
from pathlib import Path

import base  # noqa: F401 - prepara sys.path
from botops import aprobacion as ap

HAY_SSH = ap.ssh_keygen_disponible()
RUTA_SSH = ap.localizar_ssh_keygen()  # solo para configurar las pruebas; la verificación recibe la ruta fija
AHORA = datetime(2026, 10, 28, 12, 0, 0, tzinfo=timezone.utc)
ARTEFACTO = b'{"workflow": "propuesta sintetica", "nodos": 3}\n'


def _generar_clave(carpeta: Path, nombre: str) -> Path:
    clave = carpeta / nombre
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", f"prueba-{nombre}", "-f", str(clave)],
                   check=True, capture_output=True, timeout=30)
    return clave


def _firmar(clave: Path, datos: bytes, carpeta: Path, namespace: str = ap.NAMESPACE) -> str:
    archivo = carpeta / f"doc-{clave.name}-{abs(hash((datos, namespace)))}.json"  # un archivo por clave: ssh-keygen pregunta antes de sobrescribir
    archivo.write_bytes(datos)
    subprocess.run(["ssh-keygen", "-Y", "sign", "-f", str(clave), "-n", namespace, str(archivo)],
                   check=True, capture_output=True, timeout=30)
    return Path(str(archivo) + ".sig").read_text(encoding="ascii")


def _linea_firmante(principal: str, clave: Path) -> str:
    publica = Path(str(clave) + ".pub").read_text(encoding="ascii").split()
    return f'{principal} namespaces="{ap.NAMESPACE}" {publica[0]} {publica[1]}\n'


@unittest.skipUnless(HAY_SSH, "ssh-keygen no está disponible: no se pueden probar firmas")
class TestAprobacion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls._tmp.name)
        cls.henry = _generar_clave(cls.dir, "henry")
        cls.intruso = _generar_clave(cls.dir, "intruso")  # p. ej. una clave que crea el agente
        cls.firmantes = cls.dir / "allowed_signers"
        cls.firmantes.write_text(_linea_firmante("henry", cls.henry), encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def setUp(self):
        self._reg = tempfile.TemporaryDirectory()
        self.registro = Path(self._reg.name) / "consumidos"
        self.addCleanup(self._reg.cleanup)

    # ── ayudas ────────────────────────────────────────────────────────────
    def solicitud(self, **kw):
        a = dict(cliente="cliente-alfa", accion="publicacion", artefacto=ARTEFACTO, aprobador="henry",
                 ahora=AHORA, descripcion="cambio sintético")
        a.update(kw)
        return ap.crear_solicitud(**a)

    def firmada(self, clave=None, **kw):
        doc = self.solicitud(**kw)
        return doc, _firmar(clave or self.henry, doc, self.dir)

    def verificar(self, doc, firma, **kw):
        a = dict(cliente="cliente-alfa", accion="publicacion", artefacto=ARTEFACTO, firmantes=self.firmantes,
                 registro=self.registro, ahora=AHORA + timedelta(minutes=5), aprobadores={"henry"},
                 ssh_keygen=RUTA_SSH)
        a.update(kw)
        if "huella_firmantes" not in a:  # lo que fijaría el entorno del verificador para ESE archivo
            a["huella_firmantes"] = ap.hash_de_archivo(a["firmantes"]) if Path(a["firmantes"]).is_file() else "0" * 64
        return ap.verificar_y_consumir(doc, firma, **a)

    def doc_a_medida(self, cambios: dict, clave=None):
        """Documento canónico con campos alterados a propósito, firmado de verdad."""
        d = json.loads(self.solicitud())
        d.update(cambios)
        crudo = ap.canonico(d) + b"\n"
        return crudo, _firmar(clave or self.henry, crudo, self.dir)

    # ── camino feliz ──────────────────────────────────────────────────────
    def test_aprobacion_valida(self):
        doc, firma = self.firmada()
        r = self.verificar(doc, firma)
        self.assertTrue(r, r.motivo)
        self.assertEqual(r.documento["cliente"], "cliente-alfa")
        self.assertEqual(r.documento["hash_artefacto"], ap.hash_de_bytes(ARTEFACTO))
        registros = list(self.registro.glob("*.json"))
        self.assertEqual(len(registros), 1)
        self.assertEqual(json.loads(registros[0].read_text())["accion"], "publicacion")

    def test_comprobar_sin_consumir_no_gasta_la_aprobacion(self):
        doc, firma = self.firmada()
        self.assertTrue(self.verificar(doc, firma, consumir=False))
        self.assertFalse(self.registro.exists() and list(self.registro.glob("*.json")))
        self.assertTrue(self.verificar(doc, firma))

    # ── firma ─────────────────────────────────────────────────────────────
    def test_firma_alterada(self):
        doc, firma = self.firmada()
        lineas = firma.splitlines()
        cuerpo = lineas[3]
        lineas[3] = cuerpo[:10] + ("A" if cuerpo[10] != "A" else "B") + cuerpo[11:]
        r = self.verificar(doc, "\n".join(lineas) + "\n")
        self.assertFalse(r)
        self.assertIn("firma inválida", r.motivo)

    def test_firma_basura_o_vacia(self):
        doc, _ = self.firmada()
        self.assertFalse(self.verificar(doc, "esto no es una firma"))
        self.assertFalse(self.verificar(doc, ""))
        self.assertFalse(self.verificar(doc, "x" * (ap.MAX_FIRMA + 1)))

    def test_clave_no_autorizada(self):
        """El agente puede crear su propia clave y firmar, pero su clave no está en los firmantes."""
        doc, firma = self.firmada(clave=self.intruso)
        r = self.verificar(doc, firma)
        self.assertFalse(r)
        self.assertIn("no autorizada", r.motivo)

    def test_clave_propia_haciendose_pasar_por_henry(self):
        doc, firma = self.firmada(clave=self.intruso, aprobador="henry")
        self.assertFalse(self.verificar(doc, firma))

    def test_aprobador_del_documento_distinto_al_de_la_clave(self):
        doc, firma = self.firmada(aprobador="otra-persona")
        self.assertFalse(self.verificar(doc, firma))

    def test_aprobador_no_admitido_por_la_politica(self):
        doc, firma = self.firmada()
        r = self.verificar(doc, firma, aprobadores={"aprobador-sintetico"})
        self.assertFalse(r)
        self.assertIn("no está admitido", r.motivo)
        self.assertTrue(self.verificar(doc, firma, aprobadores={"henry"}))

    def test_firma_de_otro_uso_no_sirve(self):
        """Una firma hecha para otro dominio (p. ej. git) no vale como aprobación."""
        doc = self.solicitud()
        firma = _firmar(self.henry, doc, self.dir, namespace="git")
        self.assertFalse(self.verificar(doc, firma))

    def test_documento_modificado_despues_de_firmar(self):
        doc, firma = self.firmada()
        d = json.loads(doc)
        d["vence_en"] = "2027-01-01T00:00:00Z"
        r = self.verificar(ap.canonico(d) + b"\n", firma)
        self.assertFalse(r)
        self.assertIn("firma inválida", r.motivo)

    def test_archivo_de_firmantes_ajeno_y_huella_fijada(self):
        """Con la huella fijada fuera del alcance del agente, un archivo de firmantes ajeno se rechaza.
        Límite documentado: si quien ataca controla también la huella (la configuración), no hay protección."""
        ajeno = self.dir / "firmantes-ajenos"
        ajeno.write_text(_linea_firmante("henry", self.intruso), encoding="utf-8")
        doc, firma = self.firmada(clave=self.intruso)
        r = self.verificar(doc, firma, firmantes=ajeno, huella_firmantes=ap.hash_de_archivo(self.firmantes))
        self.assertFalse(r)
        self.assertIn("huella", r.motivo)
        self.assertTrue(self.verificar(doc, firma, firmantes=ajeno, consumir=False))  # huella del propio atacante
        self.assertTrue(self.verificar(*self.firmada(), huella_firmantes=ap.hash_de_archivo(self.firmantes)))

    def test_sin_archivo_de_firmantes(self):
        doc, firma = self.firmada()
        self.assertFalse(self.verificar(doc, firma, firmantes=self.dir / "no-existe"))

    # ── ligadura a cliente, acción y artefacto ────────────────────────────
    def test_cliente_distinto(self):
        doc, firma = self.firmada()
        r = self.verificar(doc, firma, cliente="cliente-beta")
        self.assertFalse(r)
        self.assertIn("otro cliente", r.motivo)

    def test_accion_distinta(self):
        doc, firma = self.firmada()
        r = self.verificar(doc, firma, accion="envio_mensaje")
        self.assertFalse(r)
        self.assertIn("otra acción", r.motivo)

    def test_hash_distinto_el_artefacto_cambio(self):
        doc, firma = self.firmada()
        r = self.verificar(doc, firma, artefacto=ARTEFACTO + b" ")
        self.assertFalse(r)
        self.assertIn("hash", r.motivo)
        self.assertFalse(self.verificar(doc, firma, artefacto=ARTEFACTO.replace(b"3", b"4")))

    def test_rechazo_no_gasta_la_aprobacion(self):
        """Un intento fallido (otro cliente) no puede quemar el nonce de una aprobación legítima."""
        doc, firma = self.firmada()
        self.assertFalse(self.verificar(doc, firma, cliente="cliente-beta"))
        self.assertFalse(self.verificar(doc, firma, artefacto=b"otro"))
        self.assertTrue(self.verificar(doc, firma))

    # ── fechas ────────────────────────────────────────────────────────────
    def test_vencida(self):
        doc, firma = self.firmada(vigencia=timedelta(minutes=30))
        r = self.verificar(doc, firma, ahora=AHORA + timedelta(minutes=30))
        self.assertFalse(r)
        self.assertIn("vencida", r.motivo)
        self.assertFalse(self.verificar(doc, firma, ahora=AHORA + timedelta(days=3)))

    def test_vigente_justo_antes_de_vencer(self):
        doc, firma = self.firmada(vigencia=timedelta(minutes=30))
        self.assertTrue(self.verificar(doc, firma, ahora=AHORA + timedelta(minutes=29, seconds=59)))

    def test_aun_no_vigente(self):
        doc, firma = self.firmada()
        r = self.verificar(doc, firma, ahora=AHORA - timedelta(hours=1))
        self.assertFalse(r)
        self.assertIn("aún no", r.motivo)
        self.assertTrue(self.verificar(doc, firma, ahora=AHORA - timedelta(seconds=30), consumir=False))  # tolerancia

    def test_vigencia_excesiva(self):
        doc, firma = self.doc_a_medida({"vence_en": "2026-10-29T13:00:00Z"})  # 25 h; crear_solicitud ya no lo permite
        r = self.verificar(doc, firma, ahora=AHORA + timedelta(minutes=1))
        self.assertFalse(r)
        self.assertIn("vigencia excesiva", r.motivo)
        doc, firma = self.firmada(vigencia=timedelta(hours=24))
        self.assertTrue(self.verificar(doc, firma, ahora=AHORA + timedelta(minutes=1)))

    def test_fechas_incoherentes(self):
        doc, firma = self.doc_a_medida({"vence_en": "2026-10-28T11:00:00Z"})  # vence antes de emitirse
        r = self.verificar(doc, firma)
        self.assertFalse(r)
        self.assertIn("incoherentes", r.motivo)
        doc, firma = self.doc_a_medida({"vence_en": "2026-10-28T12:00:00Z"})  # vence = emite
        self.assertFalse(self.verificar(doc, firma))

    def test_fecha_sin_zona_horaria(self):
        doc, firma = self.doc_a_medida({"vence_en": "2026-10-28T13:00:00"})
        r = self.verificar(doc, firma)
        self.assertFalse(r)
        self.assertIn("zona horaria", r.motivo)

    def test_ahora_sin_zona_horaria_es_error_de_uso(self):
        doc, firma = self.firmada()
        with self.assertRaises(ap.ErrorAprobacion):
            self.verificar(doc, firma, ahora=datetime(2026, 10, 28, 12, 5))

    # ── uso único ─────────────────────────────────────────────────────────
    def test_reutilizada(self):
        doc, firma = self.firmada()
        self.assertTrue(self.verificar(doc, firma))
        r = self.verificar(doc, firma)
        self.assertFalse(r)
        self.assertIn("ya fue usada", r.motivo)

    def test_limite_si_se_borra_el_registro_la_aprobacion_vigente_se_reutiliza(self):
        """Documenta el límite: el registro es lo que impide la reutilización; debe estar fuera del alcance del agente."""
        doc, firma = self.firmada()
        self.assertTrue(self.verificar(doc, firma))
        for f in self.registro.glob("*.json"):
            f.unlink()
        self.assertTrue(self.verificar(doc, firma))

    def test_aprobaciones_distintas_tienen_nonces_distintos(self):
        a, fa = self.firmada()
        b, fb = self.firmada()
        self.assertNotEqual(json.loads(a)["nonce"], json.loads(b)["nonce"])
        self.assertTrue(self.verificar(a, fa))
        self.assertTrue(self.verificar(b, fb))

    def test_consumo_concurrente_solo_uno_gana(self):
        doc, firma = self.firmada()
        resultados, barrera = [], threading.Barrier(8)

        def correr():
            barrera.wait()
            resultados.append(self.verificar(doc, firma))

        hilos = [threading.Thread(target=correr) for _ in range(8)]
        for h in hilos:
            h.start()
        for h in hilos:
            h.join()
        self.assertEqual(len(resultados), 8)
        self.assertEqual(sum(1 for r in resultados if r), 1, [r.motivo for r in resultados])
        self.assertEqual(len(list(self.registro.glob("*.json"))), 1)

    def test_registro_no_escribible_no_ejecuta(self):
        doc, firma = self.firmada()
        self.registro.parent.mkdir(parents=True, exist_ok=True)
        self.registro.write_text("soy un archivo, no una carpeta")
        r = self.verificar(doc, firma)
        self.assertFalse(r)
        self.assertIn("no se ejecuta", r.motivo)

    # ── documento malformado ──────────────────────────────────────────────
    def test_json_malformado(self):
        _, firma = self.firmada()
        for crudo in (b"{no es json", b"", b"[]", b"null", b"\xff\xfe", b'{"cliente": NaN}', b"x" * (ap.MAX_DOCUMENTO + 1)):
            r = self.verificar(crudo, firma)
            self.assertFalse(r, crudo[:20])

    def test_campos_de_mas_o_de_menos(self):
        d = json.loads(self.solicitud())
        d["nota_extra"] = "x"
        crudo = ap.canonico(d) + b"\n"
        self.assertIn("sobran", self.verificar(crudo, _firmar(self.henry, crudo, self.dir)).motivo)
        del d["nota_extra"], d["nonce"]
        crudo = ap.canonico(d) + b"\n"
        self.assertIn("faltan", self.verificar(crudo, _firmar(self.henry, crudo, self.dir)).motivo)

    def test_claves_duplicadas_y_forma_no_canonica(self):
        d = json.loads(self.solicitud())
        bonito = json.dumps(d, indent=2).encode()  # firmado de verdad, pero no canónico
        r = self.verificar(bonito, _firmar(self.henry, bonito, self.dir))
        self.assertFalse(r)
        self.assertIn("canónica", r.motivo)
        duplicado = ap.canonico(d)[:-1] + b',"cliente":"cliente-beta"}\n'
        r = self.verificar(duplicado, _firmar(self.henry, duplicado, self.dir))
        self.assertFalse(r)
        self.assertIn("malformado", r.motivo)

    def test_formatos_invalidos_y_nonce_con_ruta(self):
        for campo, valor in (("nonce", "../../escape" + "0" * 20), ("cliente", "Cliente Alfa"),
                             ("hash_artefacto", "abc"), ("aprobador", "-oProxy"), ("accion", "A;b"),
                             ("descripcion", "dos\nlineas"), ("version", True), ("version", 1.0),
                             ("cliente", "cliente-alfa\n"), ("nonce", "0" * 32 + "\n"), ("accion", "publicacion\n"),
                             ("aprobador", "henry\n"), ("hash_artefacto", "a" * 64 + "\n")):
            crudo, firma = self.doc_a_medida({campo: valor})
            r = self.verificar(crudo, firma)
            self.assertFalse(r, campo)
            self.assertTrue("formato inválido" in r.motivo or "versión no soportada" in r.motivo
                            or "una línea" in r.motivo, f"{campo}: {r.motivo}")
        self.assertFalse(self.registro.exists() and list(self.registro.rglob("*")))

    # ── ayudas de la persona ──────────────────────────────────────────────
    def test_resumen_para_persona_avisa_si_el_hash_no_coincide(self):
        doc = self.solicitud()
        self.assertIn("COINCIDE con el archivo", ap.resumen_para_persona(doc, ARTEFACTO))
        self.assertIn("NO COINCIDE", ap.resumen_para_persona(doc, b"otro"))
        self.assertIn("cliente-alfa", ap.resumen_para_persona(doc))

    def test_hash_de_archivo_es_de_bytes_exactos(self):
        f = self.dir / "a.bin"
        f.write_bytes(b"a\r\nb")
        self.assertEqual(ap.hash_de_archivo(f), ap.hash_de_bytes(b"a\r\nb"))
        self.assertNotEqual(ap.hash_de_archivo(f), ap.hash_de_bytes(b"a\nb"))

    def test_crear_solicitud_rechaza_datos_invalidos(self):
        with self.assertRaises(ap.ErrorAprobacion):
            self.solicitud(cliente="Mal Cliente")
        with self.assertRaises(ap.ErrorAprobacion):
            self.solicitud(ahora=datetime(2026, 10, 28, 12, 0))

    def test_descripcion_con_caracteres_peligrosos(self):
        for malo in ("a\x07b", "a\x85b", "a\u202eb", "a\u2066b", "a\u200fb", "a\u2028b", "a\u2029b", "a\x7fb",
                     "a\ud800b", "x" * 301):
            crudo, firma = self.doc_a_medida({"descripcion": malo})
            r = self.verificar(crudo, firma)
            self.assertFalse(r, repr(malo))
            self.assertIn("descripcion", r.motivo)
            with self.assertRaises(ap.ErrorAprobacion):
                self.solicitud(descripcion=malo)
        self.assertTrue(self.verificar(*self.doc_a_medida({"descripcion": "Publicación — acción ñ"}), consumir=False))

    def test_version_y_forma_canonica_exacta(self):
        doc, firma = self.firmada()
        for crudo in (doc.rstrip(b"\n"), doc + b"\n", doc + b"\n\n\n"):
            self.assertFalse(self.verificar(crudo, _firmar(self.henry, crudo, self.dir)), crudo[-3:])
        self.assertTrue(self.verificar(doc, firma, consumir=False))

    def test_firma_no_ascii_se_rechaza_sin_excepcion(self):
        doc, firma = self.firmada()
        r = self.verificar(doc, firma + "\u00f1\u2603")
        self.assertFalse(r)

    def test_entorno_roto_se_rechaza_sin_excepcion(self):
        doc, firma = self.firmada()
        for error in (PermissionError("x"), OSError("y"), subprocess.TimeoutExpired("ssh-keygen", 1), UnicodeError("z")):
            with mock.patch.object(ap.subprocess, "run", side_effect=error):
                r = self.verificar(doc, firma)
            self.assertFalse(r, repr(error))
        with mock.patch.object(ap.shutil, "rmtree", side_effect=PermissionError("limpieza")):
            self.assertTrue(self.verificar(doc, firma, consumir=False))  # la limpieza usa ignore_errors, no rompe

    def test_vigencia_de_la_solicitud_acotada(self):
        for v in (timedelta(0), timedelta(minutes=-5), timedelta(hours=24, seconds=1), timedelta(days=30), 60):
            with self.assertRaises(ap.ErrorAprobacion, msg=repr(v)):
                self.solicitud(vigencia=v)
        self.assertIn(b"2026-10-29T12:00:00Z", self.solicitud(vigencia=timedelta(hours=24)))

    # ── límites de tamaño ─────────────────────────────────────────────────
    def test_limites_de_tamano(self):
        doc, firma = self.firmada()
        r = self.verificar(b"{" + b" " * ap.MAX_DOCUMENTO + b"}", firma)
        self.assertIn("demasiado grande", r.motivo)
        r = self.verificar(doc, "A" * (ap.MAX_FIRMA + 1))
        self.assertIn("demasiado grande", r.motivo)
        grande = self.dir / "firmantes-grandes"
        grande.write_bytes(b"#" * (ap.MAX_FIRMANTES + 1))
        r = self.verificar(doc, firma, firmantes=grande, huella_firmantes=ap.hash_de_archivo(grande))
        self.assertIn("demasiado grande", r.motivo)
        with mock.patch.object(ap, "MAX_ARTEFACTO", 10):
            r = self.verificar(doc, firma)
        self.assertIn("tamaño", r.motivo)

    # ── parámetros obligatorios: nunca fallan abiertos ────────────────────
    def test_aprobadores_obligatorios(self):
        doc, firma = self.firmada()
        for valor in (None, set(), [], "henry", b"henry", {1}, 5):
            r = self.verificar(doc, firma, aprobadores=valor)
            self.assertFalse(r, repr(valor))
            self.assertIn("aprobadores", r.motivo)
        self.assertTrue(self.verificar(doc, firma, aprobadores=["henry"]))

    def test_huella_de_firmantes_obligatoria(self):
        doc, firma = self.firmada()
        for valor in (None, "", "abc", "g" * 64, 5, "a" * 64 + "\n"):
            r = self.verificar(doc, firma, huella_firmantes=valor)
            self.assertFalse(r, repr(valor))
            self.assertIn("huella", r.motivo)
        with self.assertRaises(TypeError):  # ni siquiera existe una llamada sin ella
            ap.verificar_y_consumir(doc, firma, cliente="cliente-alfa", accion="publicacion", artefacto=ARTEFACTO,
                                    firmantes=self.firmantes, registro=self.registro, ahora=AHORA,
                                    aprobadores={"henry"}, ssh_keygen=RUTA_SSH)
        self.assertTrue(self.verificar(doc, firma, huella_firmantes=ap.hash_de_archivo(self.firmantes).upper()))

    # ── el verificador no se deja engañar por el entorno ──────────────────
    def test_ruta_de_ssh_keygen_obligatoria_y_absoluta(self):
        doc, firma = self.firmada()
        for valor in (None, "", "ssh-keygen", "ssh-keygen.exe", "./ssh-keygen", str(self.dir),
                      str(self.dir / "no-existe" / "ssh-keygen")):
            r = self.verificar(doc, firma, ssh_keygen=valor)
            self.assertFalse(r, repr(valor))
        self.assertTrue(self.verificar(doc, firma, ssh_keygen=Path(RUTA_SSH)))

    def test_ssh_keygen_falso_en_el_path_no_se_usa(self):
        """Un ssh-keygen.bat que sale con 0 y antepuesto al PATH aceptaría cualquier firma si se buscara por PATH."""
        falso = self.dir / "falso"
        falso.mkdir(exist_ok=True)
        (falso / "ssh-keygen.bat").write_text("@echo off\r\nexit /b 0\r\n")
        (falso / "ssh-keygen").write_text("#!/bin/sh\nexit 0\n")
        os_path = os.pathsep.join([str(falso), os.environ.get("PATH", "")])
        doc = self.solicitud()
        de_intruso, de_henry = _firmar(self.intruso, doc, self.dir), _firmar(self.henry, doc, self.dir)  # antes de tocar el PATH
        with mock.patch.dict(os.environ, {"PATH": os_path}):
            self.assertFalse(self.verificar(doc, "-----BEGIN SSH SIGNATURE-----\nbasura\n-----END SSH SIGNATURE-----\n"))
            self.assertFalse(self.verificar(doc, de_intruso))
            self.assertTrue(self.verificar(doc, de_henry, consumir=False))

    def test_binario_no_autorizado_por_nombre(self):
        """Aunque se configure la ruta absoluta de un .bat o de otro programa, se rechaza por el nombre."""
        falso = self.dir / "falso-bin"
        falso.mkdir(exist_ok=True)
        doc = self.solicitud()
        for nombre in ("ssh-keygen.bat", "ssh-keygen.cmd", "ssh-keygen.ps1", "otro.exe", "ssh-keygen2.exe"):
            (falso / nombre).write_text("@exit /b 0\n")
            r = self.verificar(doc, "-----BEGIN SSH SIGNATURE-----\nbasura\n-----END SSH SIGNATURE-----\n",
                               ssh_keygen=falso / nombre)
            self.assertFalse(r, nombre)
            self.assertIn("ssh-keygen", r.motivo)

    def test_sha256_del_binario(self):
        doc, firma = self.firmada()
        buena = ap.hash_de_archivo(RUTA_SSH)
        self.assertTrue(self.verificar(doc, firma, ssh_keygen_sha256=buena, consumir=False))
        for malo in ("0" * 64, "abc", 5):
            r = self.verificar(doc, firma, ssh_keygen_sha256=malo)
            self.assertFalse(r, repr(malo))

    def test_codigo_de_salida_cero_no_basta(self):
        """Si un binario falso devuelve 0, hace falta además la línea exacta «Good ... for <aprobador>»."""
        doc, firma = self.firmada()

        def ejecutado(salida: bytes):
            return mock.patch.object(ap.subprocess, "run",
                                     return_value=subprocess.CompletedProcess([], 0, stdout=salida, stderr=b""))

        buena = b'Good "botops-aprobacion" signature for henry with ED25519 key SHA256:AbC+/12=\n'
        for salida in (b"", b"OK\n", buena.replace(b"henry", b"otro"), buena.replace(b"botops-aprobacion", b"git"),
                       b"x " + buena, buena.replace(b"henry with", b"henry-x with"),
                       b'Good "botops-aprobacion" signature for henry\n'):
            with ejecutado(salida):
                r = self.verificar(doc, firma)
            self.assertFalse(r, salida)
            self.assertIn("no confirmó", r.motivo)
        with ejecutado(buena):  # un binario que imita la salida pasa: por eso ssh_keygen_sha256 y el entorno
            self.assertTrue(self.verificar(doc, firma, consumir=False))

    def test_firmantes_sustituidos_durante_la_verificacion(self):
        """Un proceso del mismo usuario cambia la copia temporal entre el hash y la ejecución: se detecta."""
        intruso = _linea_firmante("henry", self.intruso).encode()
        doc, firma = self.firmada(clave=self.intruso)
        real = subprocess.run

        def con_sustitucion(cmd, **kw):
            Path(cmd[cmd.index("-f") + 1]).write_bytes(intruso)
            return real(cmd, **kw)

        with mock.patch.object(ap.subprocess, "run", side_effect=con_sustitucion):
            r = self.verificar(doc, firma)
        self.assertFalse(r)
        self.assertIn("cambiaron mientras se verificaba", r.motivo)
        self.assertFalse(self.registro.exists() and list(self.registro.glob("*.json")))

    def test_firma_sustituida_durante_la_verificacion(self):
        doc, firma = self.firmada()
        otra = _firmar(self.henry, self.solicitud(), self.dir)
        real = subprocess.run

        def con_sustitucion(cmd, **kw):
            Path(cmd[cmd.index("-s") + 1]).write_text(otra, encoding="ascii")
            return real(cmd, **kw)

        with mock.patch.object(ap.subprocess, "run", side_effect=con_sustitucion):
            self.assertFalse(self.verificar(doc, firma))


class TestSinSshKeygen(unittest.TestCase):
    """No necesitan ssh-keygen: comprueban que su ausencia o una ruta mala rechaza, nunca acepta."""

    def test_sin_ssh_keygen_se_rechaza(self):
        with tempfile.TemporaryDirectory() as tmp:
            firmantes = Path(tmp, "firmantes")
            firmantes.write_text("henry ssh-ed25519 AAAA\n")
            doc = ap.crear_solicitud("cliente-alfa", "publicacion", ARTEFACTO, "henry", AHORA)
            for ruta in (None, "", "ssh-keygen", str(Path(tmp, "ssh-keygen.exe")), str(Path(tmp, "ssh-keygen"))):
                r = ap.verificar_y_consumir(
                    doc, "-----BEGIN SSH SIGNATURE-----\nx\n-----END SSH SIGNATURE-----\n", cliente="cliente-alfa",
                    accion="publicacion", artefacto=ARTEFACTO, firmantes=firmantes, registro=Path(tmp, "reg"),
                    ahora=AHORA + timedelta(minutes=1), aprobadores={"henry"},
                    huella_firmantes=ap.hash_de_archivo(firmantes), ssh_keygen=ruta)
                self.assertFalse(r, repr(ruta))
            self.assertFalse(Path(tmp, "reg").exists())

    def test_localizar_ssh_keygen_devuelve_ruta_absoluta_o_none(self):
        ruta = ap.localizar_ssh_keygen()
        self.assertTrue(ruta is None or Path(ruta).is_absolute())


if __name__ == "__main__":
    unittest.main()
