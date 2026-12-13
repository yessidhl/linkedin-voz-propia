"""Pruebas de los revisores locales. Solo biblioteca estándar: python3 -m unittest discover tests"""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(RAIZ, "skills", "linkedin-voz-propia", "scripts")
MUESTRAS = os.path.join(RAIZ, "tests", "muestras")


def cargar(nombre):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(SCRIPTS, nombre + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rt = cargar("revisar_texto")
ra = cargar("revisar_archivo")
LEX = rt.cargar_lexico()


def leer(nombre):
    with open(os.path.join(MUESTRAS, nombre), encoding="utf-8") as f:
        return f.read()


def gravedades(hallazgos):
    return [g for g, _ in hallazgos]


class RevisarTexto(unittest.TestCase):
    def test_texto_marcado_tiene_altos(self):
        h, _ = rt.revisar(leer("marcado.txt"), "publicacion", LEX)
        mensajes = " ".join(m for _, m in h)
        self.assertIn("ALTO", gravedades(h))
        self.assertIn("guiones largos", mensajes)
        self.assertIn("Apertura genérica", mensajes)
        self.assertIn("no es X, es Y", mensajes)
        self.assertIn("hashtags", mensajes)
        self.assertIn("Tríada", mensajes)

    def test_texto_limpio_sin_altos(self):
        h, palabras = rt.revisar(leer("limpio.txt"), "publicacion", LEX)
        self.assertNotIn("ALTO", gravedades(h), h)
        self.assertTrue(120 <= palabras <= 220, palabras)

    def test_invisibles_y_limpiar(self):
        texto = leer("invisibles.txt")
        h, _ = rt.revisar(texto, "publicacion", LEX)
        self.assertTrue(any("invisibles" in m for _, m in h))
        limpio, n = rt.limpiar(texto)
        self.assertEqual(n, 2)
        h2, _ = rt.revisar(limpio, "publicacion", LEX)
        self.assertFalse(any("invisibles" in m for _, m in h2))

    def test_limpiar_no_toca_tildes_ni_enies(self):
        texto = "Año, canción, pingüino y «comillas»."
        self.assertEqual(rt.limpiar(texto), (texto, 0))

    def test_comentario_con_muletilla(self):
        h, _ = rt.revisar(leer("comentario_muletilla.txt"), "comentario", LEX)
        self.assertTrue(any("muletilla" in m for _, m in h))

    def test_enlace_en_el_cuerpo(self):
        h, _ = rt.revisar("Más detalles en miweb.com y en el primer comentario.", "publicacion", LEX)
        self.assertTrue(any("enlace" in m for _, m in h))

    def test_dato_por_confirmar(self):
        h, _ = rt.revisar("Crecimos {{porcentaje}} en un año.", "publicacion", LEX)
        self.assertTrue(any("por confirmar" in m for _, m in h))

    def test_cli_sale_con_1_si_hay_altos(self):
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "revisar_texto.py"),
                            os.path.join(MUESTRAS, "marcado.txt")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)


class Lexico(unittest.TestCase):
    def test_estructura(self):
        self.assertIn("grupos", LEX)
        self.assertIn("aperturas_comentario", LEX)
        self.assertIn("vigilar", LEX)
        for nombre, g in LEX["grupos"].items():
            self.assertIn(g["gravedad"], {"ALTO", "MEDIO", "BAJO"}, nombre)
            self.assertTrue(g["frases"], nombre)
            for f in g["frases"]:
                self.assertEqual(f, f.lower(), f"{nombre}: «{f}» debe ir en minúsculas")


class RevisarArchivo(unittest.TestCase):
    def _tmp(self, datos, sufijo):
        fd, ruta = tempfile.mkstemp(suffix=sufijo)
        with os.fdopen(fd, "wb") as f:
            f.write(datos)
        self.addCleanup(os.remove, ruta)
        return ruta

    def test_png_limpio(self):
        png = b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\x00IEND\xaeB`\x82"
        t, avisos, _, graves = ra.revisar(self._tmp(png, ".png"))
        self.assertEqual(t, "PNG")
        self.assertEqual(graves, [])

    def test_video_con_c2pa(self):
        mp4 = b"\x00\x00\x00\x18ftypisom" + b"\x00" * 16 + b"jumdc2pa urn:c2pa:demo"
        _, _, _, graves = ra.revisar(self._tmp(mp4, ".mp4"))
        self.assertTrue(any("C2PA" in g for g in graves))

    def test_no_confunde_claudia(self):
        datos = b"%PDF-1.4\n/Author (Claudia Restrepo)\n"
        _, avisos, _, _ = ra.revisar(self._tmp(datos, ".pdf"))
        self.assertFalse(any("Claude" in a for a in avisos))


class SinRed(unittest.TestCase):
    def test_scripts_no_importan_red(self):
        prohibidos = ("socket", "urllib", "http.client", "requests", "ftplib", "smtplib")
        for nombre in os.listdir(SCRIPTS):
            if nombre.endswith(".py"):
                with open(os.path.join(SCRIPTS, nombre), encoding="utf-8") as f:
                    codigo = f.read()
                for p in prohibidos:
                    self.assertNotIn("import " + p, codigo, nombre)
                    self.assertNotIn("from " + p, codigo, nombre)


if __name__ == "__main__":
    unittest.main()
