"""Capturas de videos en Git: reducidas y revisadas (ADR 0012)."""
import re
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VIDEOS = RAIZ / "conocimiento" / "lucidbot" / "videos"
MAX_BYTES = 300 * 1024
EXTENSIONES = {".png", ".jpg", ".jpeg", ".webp"}
MULTIMEDIA = {".mp4", ".webm", ".mkv", ".mov", ".m4a", ".mp3", ".wav", ".opus"}


class Capturas(unittest.TestCase):
    def capturas(self):
        carpeta = VIDEOS / "capturas"
        return [p for p in carpeta.iterdir() if p.is_file() and p.name != ".gitkeep"] if carpeta.is_dir() else []

    def test_formato_y_tamano(self):
        for p in self.capturas():
            self.assertIn(p.suffix.lower(), EXTENSIONES, p.name)
            self.assertLessEqual(p.stat().st_size, MAX_BYTES, f"{p.name}: reducir a ≤ 300 KB")

    def test_cada_captura_citada_y_revisada(self):
        fichas = "\n".join(f.read_text(encoding="utf-8") for f in (VIDEOS / "fichas").glob("*.md")) \
            if (VIDEOS / "fichas").is_dir() else ""
        for p in self.capturas():
            linea = re.search(rf"^.*capturas/{re.escape(p.name)}.*$", fichas, re.M)
            self.assertIsNotNone(linea, f"{p.name} no aparece en ninguna ficha")
            self.assertRegex(linea.group(0), r"revisada \d{4}-\d{2}-\d{2}", f"{p.name} sin revisión")

    def test_sin_multimedia_en_conocimiento(self):
        for p in VIDEOS.rglob("*") if VIDEOS.is_dir() else []:
            self.assertNotIn(p.suffix.lower(), MULTIMEDIA, f"{p}: el multimedia va a la caché local")


if __name__ == "__main__":
    unittest.main()
