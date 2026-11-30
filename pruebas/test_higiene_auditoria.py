"""Higiene del repositorio para las auditorías trimestrales de LucidBot.

Especificación: docs/auditoria/AUDITORIA_LUCIDBOT_TRIMESTRAL_CLAUDE_CODE.md, F0.
Falla si Git versiona archivos de una carpeta `data/` o si un archivo versionado
contiene un patrón de celular colombiano o de documento de identidad rotulado.
Solo lee la lista de archivos de Git y su texto; no imprime coincidencias
completas (se enmascaran) para no repetir un dato personal en la salida.
"""
import hashlib
import re
import subprocess
import unittest

from base import RAIZ

# Celular colombiano: 3XX XXX XXXX con o sin +57 y separadores.
TELEFONO = re.compile(r"(?<![\w.])(?:\+?57[\s-]?)?3[0-5]\d[\s-]?\d{3}[\s-]?\d{4}(?![\w])")
# Documento rotulado: «CC 12345678», «C.C. 1.065.123.456», «cédula: …», «NIT …».
DOCUMENTO = re.compile(
    r"(?i)\b(?:c\.?\s?c\.?|c[ée]dula|documento|nit)\s*(?:n[oº°.]*\s*)?[:#]?\s*"
    r"(\d{1,3}(?:[.\s]\d{3}){1,3}|\d{6,10})(?:-\d)?\b"
)
EXTENSIONES_TEXTO = {".md", ".json", ".py", ".txt", ".csv", ".yml", ".yaml", ".html", ".js", ".toml"}
# Datos sintéticos de prueba: patrones ficticios permitidos a propósito.
EXCLUIDOS = ("pruebas/",)
# Valores ficticios usados como ejemplo en todo el repositorio (no son de nadie).
SINTETICOS = {"3001234567", "1020345678"}
# Falsos positivos revisados uno a uno: ruta → huellas SHA-256 (12 primeros) de los dígitos.
# Solo se añade una excepción tras comprobar el contexto; nunca se guarda el número.
EXCEPCIONES = {
    # Índices de registro de Rekor (transparencia de firmas), no teléfonos. Revisado 2026-11-11.
    "docs/propuestas/n8n-mcp-runtime.md": {"*"},
    # Cédula de ejemplo hecha solo de ceros en casos sintéticos y su evaluación. Revisado 2026-11-30.
    "clientes/mi-futuro/evaluaciones/2026-11-17-bot-ventas-atencion/resultado-6.json": {"7e071fd9b023"},
    "clientes/mi-futuro/evaluaciones/2026-11-20-bot-ventas-atencion-v2/casos-v3.json": {"7e071fd9b023"},
    # Ejemplo de la variable de teléfono de una plantilla (3 seguido de nueve ceros). Revisado 2026-11-30.
    "clientes/mi-futuro/propuestas/2026-11-24-avisos-equipo-whatsapp/diseno/plantillas-whatsapp.md": {"d59718945ff6"},
    # Teléfonos ficticios de los datos inventados de prueba (+57 300 000 …). Revisado 2026-11-30.
    "clientes/mi-futuro/propuestas/2026-10-28-ecosistema-lucid.md": {"fe3feafc603e", "5b057224d44f"},
}
# EXCLUSIÓN TEMPORAL. Tarea abierta: HANDOFF.md de la raíz, sección «Pendientes humanos»,
# entrada «Higiene: coincidencias de teléfono en archivos de otros clientes (2026-11-12)».
# Esta lista debe quedar vacía al cerrar esa tarea.
# Coincidencias en archivos de OTROS clientes que el auditor de un cliente no puede abrir
# (aislamiento). Quedan fuera de esta prueba mientras exista la tarea abierta en el HANDOFF.md
# de la raíz («Higiene: 6 coincidencias…», 2026-11-12, decisión de Henry). Al resolverla se
# borra la entrada; no se añaden rutas aquí sin una tarea registrada.
PENDIENTES_OTROS_CLIENTES = {
    "clientes/mi-futuro/propuestas/2026-10-28-ecosistema-lucid.md",
    "clientes/tortas-negle/propuestas/2026-10-28-ecosistema-lucid.md",
}


def _archivos_versionados():
    salida = subprocess.run(
        ["git", "-C", str(RAIZ), "ls-files", "-z"], capture_output=True, check=True
    ).stdout.decode("utf-8", "replace")
    return [r for r in salida.split("\0") if r]


def _enmascarar(texto):
    return texto[:2] + "*" * max(0, len(texto) - 4) + texto[-2:]


def buscar_patrones(texto):
    """Coincidencias de teléfono o documento en `texto` (para las pruebas sintéticas)."""
    return [m.group(0) for m in TELEFONO.finditer(texto)] + [m.group(0) for m in DOCUMENTO.finditer(texto)]


class PatronesSinteticos(unittest.TestCase):
    def test_detecta_celular_y_documento(self):
        self.assertTrue(buscar_patrones("llamar al 300 123 4567"))
        self.assertTrue(buscar_patrones("tel +57 315-000-0000"))
        self.assertTrue(buscar_patrones("CC 1.065.000.000"))
        self.assertTrue(buscar_patrones("cédula: 12345678"))

    def test_no_confunde_fechas_ids_ni_cuentas(self):
        for texto in ("2026-11-10", "acc=1638151", "hash 3a5f00112233", "T-20261110-02", "v1.1 3.200 casos"):
            self.assertEqual(buscar_patrones(texto), [], texto)


class HigieneRepositorio(unittest.TestCase):
    def setUp(self):
        try:
            self.archivos = _archivos_versionados()
        except (OSError, subprocess.CalledProcessError):
            self.skipTest("sin Git disponible")

    def test_ninguna_carpeta_data_versionada(self):
        en_data = [r for r in self.archivos if "/data/" in "/" + r]
        self.assertEqual(en_data, [], "archivos de data/ versionados")

    def test_sin_telefonos_ni_documentos_en_archivos_versionados(self):
        self.assertEqual(self._hallados(lambda r: r not in PENDIENTES_OTROS_CLIENTES), [],
                         "posibles datos personales en archivos versionados")

    def test_puerta_por_cliente_auditado(self):
        """Puerta de fase de una auditoría: solo los archivos del cliente auditado, sin excepciones."""
        for cliente in sorted({r.split("/")[1] for r in self.archivos
                               if re.match(r"clientes/[^/]+/auditorias/\d{4}-\d{2}/HANDOFF\.md$", r)}):
            with self.subTest(cliente=cliente):
                self.assertEqual(self._hallados(lambda r: r.startswith(f"clientes/{cliente}/")), [])

    def test_pendientes_siguen_existiendo(self):
        """Una ruta pendiente que ya no está versionada debe salir de la lista."""
        self.assertEqual(sorted(PENDIENTES_OTROS_CLIENTES - set(self.archivos)), [])

    def _hallados(self, incluir):
        hallados = []
        for ruta in self.archivos:
            if not incluir(ruta):
                continue
            if ruta.startswith(EXCLUIDOS) or not any(ruta.endswith(e) for e in EXTENSIONES_TEXTO):
                continue
            try:
                texto = (RAIZ / ruta).read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            if "*" in EXCEPCIONES.get(ruta, ()):
                continue
            for coincidencia in buscar_patrones(texto):
                digitos = re.sub(r"\D", "", coincidencia)
                if digitos[-10:] in SINTETICOS or digitos in SINTETICOS:
                    continue
                huella = hashlib.sha256(digitos.encode()).hexdigest()[:12]
                if huella in EXCEPCIONES.get(ruta, ()):
                    continue
                hallados.append(f"{ruta}: {_enmascarar(coincidencia)} ({huella})")
        return hallados


if __name__ == "__main__":
    unittest.main()
