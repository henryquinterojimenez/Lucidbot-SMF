import json
import unittest

from base import arbol_dos_clientes, politica
from botops.aislamiento import ErrorAislamiento, cargar_politica, credencial, ruta_cliente


class TestAislamiento(unittest.TestCase):
    def setUp(self):
        self.tmp, self.raiz = arbol_dos_clientes()

    def tearDown(self):
        self.tmp.cleanup()

    def test_ruta_propia_permitida(self):
        r = ruta_cliente("cliente-alfa", "privado/dato.txt", self.raiz)
        self.assertEqual(r.read_text(encoding="utf-8"), "secreto de cliente-alfa")

    def test_no_sale_hacia_otro_cliente(self):
        for intento in ("../cliente-beta/privado/dato.txt", "..\\cliente-beta\\politica.json",
                        "privado/../../cliente-beta/privado/dato.txt", "../../AGENTS.md"):
            with self.assertRaises(ErrorAislamiento, msg=intento):
                ruta_cliente("cliente-alfa", intento, self.raiz)

    def test_ruta_absoluta_ajena_rechazada(self):
        ajena = str(self.raiz / "clientes" / "cliente-beta" / "privado" / "dato.txt")
        with self.assertRaises(ErrorAislamiento):
            ruta_cliente("cliente-alfa", ajena, self.raiz)

    def test_ids_invalidos(self):
        for malo in ("../x", "Cliente", "_plantilla", "a b", "", "a/b"):
            with self.assertRaises(ErrorAislamiento, msg=malo):
                ruta_cliente(malo, "x", self.raiz)

    def test_politica_suplantada(self):
        archivo = self.raiz / "clientes" / "cliente-alfa" / "politica.json"
        archivo.write_text(json.dumps(politica("cliente-beta")), encoding="utf-8")
        with self.assertRaises(ErrorAislamiento):
            cargar_politica("cliente-alfa", self.raiz)

    def test_credenciales_por_prefijo(self):
        entorno = {"CLIENTEALFA_LUCIDBOT_TOKEN": "tok-alfa", "CLIENTEBETA_LUCIDBOT_TOKEN": "tok-beta"}
        p = politica("cliente-alfa")
        self.assertEqual(credencial(p, "LUCIDBOT_TOKEN", entorno), "tok-alfa")
        # Pedir la credencial ajena por su nombre completo no la devuelve.
        with self.assertRaises(ErrorAislamiento):
            credencial(p, "CLIENTEBETA_LUCIDBOT_TOKEN", entorno)

    def test_credencial_ausente(self):
        with self.assertRaises(ErrorAislamiento):
            credencial(politica("cliente-alfa"), "LUCIDBOT_TOKEN", {})


if __name__ == "__main__":
    unittest.main()
