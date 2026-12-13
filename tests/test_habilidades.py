"""Valida cada habilidad contra la especificación de Agent Skills (agentskills.io) y los manifiestos del plugin."""
import json
import os
import re
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(RAIZ, "skills")
CAMPOS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
NOMBRE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def frontmatter(ruta):
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    assert texto.startswith("---\n"), f"{ruta}: el frontmatter debe empezar en la línea 1"
    fin = texto.index("\n---\n", 4)
    campos, actual = {}, None
    for linea in texto[4:fin].splitlines():
        if not linea.strip():
            continue
        if linea.startswith("  ") and actual:
            k, _, v = linea.strip().partition(":")
            campos[actual][k.strip()] = v.strip().strip('"')
            continue
        k, _, v = linea.partition(":")
        actual = k.strip()
        campos[actual] = v.strip() if v.strip() else {}
    return campos, texto[fin + 5:]


def habilidades():
    return sorted(d for d in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, d, "SKILL.md")))


class Especificacion(unittest.TestCase):
    def test_hay_habilidades(self):
        self.assertTrue(habilidades())

    def test_frontmatter(self):
        for d in habilidades():
            with self.subTest(habilidad=d):
                fm, cuerpo = frontmatter(os.path.join(SKILLS, d, "SKILL.md"))
                self.assertLessEqual(set(fm) - CAMPOS, set(), "campos no permitidos")
                self.assertEqual(fm.get("name"), d, "name debe coincidir con la carpeta")
                self.assertRegex(fm["name"], NOMBRE)
                self.assertLessEqual(len(fm["name"]), 64)
                self.assertTrue(0 < len(fm.get("description", "")) <= 1024)
                if "metadata" in fm:
                    self.assertIsInstance(fm["metadata"], dict)
                self.assertLess(len(cuerpo.splitlines()), 500, "el cuerpo debe tener menos de 500 líneas")

    def test_rutas_citadas_existen(self):
        for d in habilidades():
            base = os.path.join(SKILLS, d)
            with open(os.path.join(base, "SKILL.md"), encoding="utf-8") as f:
                texto = f.read()
            for ruta in set(re.findall(r"`((?:scripts|plantillas|references|evals)/[\w./-]+)`", texto)):
                with self.subTest(habilidad=d, ruta=ruta):
                    self.assertTrue(os.path.exists(os.path.join(base, ruta)), ruta)

    def test_evals(self):
        for d in habilidades():
            ruta = os.path.join(SKILLS, d, "evals", "evals.json")
            with self.subTest(habilidad=d):
                self.assertTrue(os.path.isfile(ruta), "falta evals/evals.json")
                with open(ruta, encoding="utf-8") as f:
                    ev = json.load(f)
                self.assertEqual(ev["skill_name"], d)
                ids = [e["id"] for e in ev["evals"]]
                self.assertEqual(len(ids), len(set(ids)))
                for e in ev["evals"]:
                    self.assertTrue(e["prompt"] and e["expected_output"])
                    self.assertTrue(e.get("assertions"), f"eval {e['id']} sin aserciones")


class Manifiestos(unittest.TestCase):
    def test_versiones_coinciden(self):
        with open(os.path.join(RAIZ, ".claude-plugin", "plugin.json"), encoding="utf-8") as f:
            plugin = json.load(f)
        with open(os.path.join(RAIZ, ".claude-plugin", "marketplace.json"), encoding="utf-8") as f:
            mercado = json.load(f)
        self.assertRegex(plugin["name"], NOMBRE)
        entrada = [p for p in mercado["plugins"] if p["name"] == plugin["name"]]
        self.assertEqual(len(entrada), 1)
        self.assertEqual(entrada[0]["version"], plugin["version"])
        fm, _ = frontmatter(os.path.join(SKILLS, plugin["name"], "SKILL.md"))
        self.assertEqual(fm["metadata"]["version"], plugin["version"])
        with open(os.path.join(RAIZ, "CHANGELOG.md"), encoding="utf-8") as f:
            self.assertIn("## " + plugin["version"], f.read(), "falta la versión en CHANGELOG.md")


class SinInvisibles(unittest.TestCase):
    def test_repositorio_sin_invisibles(self):
        invisibles = set(chr(c) for c in list(range(0x200B, 0x2010)) + list(range(0x2060, 0x2065)) + [0xFEFF])
        for base, dirs, archivos in os.walk(RAIZ):
            dirs[:] = [d for d in dirs if d != ".git"]
            if os.path.relpath(base, RAIZ).startswith(os.path.join("tests", "muestras")):
                continue
            for a in archivos:
                if a.endswith((".md", ".py", ".json", ".yml", ".txt")):
                    with open(os.path.join(base, a), encoding="utf-8") as f:
                        texto = f.read()
                    with self.subTest(archivo=a):
                        self.assertFalse(invisibles & set(texto))


if __name__ == "__main__":
    unittest.main()
