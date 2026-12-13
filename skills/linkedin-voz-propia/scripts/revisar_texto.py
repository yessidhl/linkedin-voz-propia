#!/usr/bin/env python3
"""Revisa un borrador de LinkedIn antes de publicarlo.

Solo usa la biblioteca estandar y no abre conexiones de red.
Uso:
  python3 revisar_texto.py borrador.txt             # informe
  python3 revisar_texto.py borrador.txt --limpiar   # escribe borrador.limpio.txt sin caracteres invisibles
  python3 revisar_texto.py borrador.txt --tipo comentario
"""
import argparse
import json
import os
import re
import sys
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))

INVISIBLES = {
    "\u200b": "espacio de ancho cero",
    "\u200c": "separador de ancho cero",
    "\u200d": "unión de ancho cero",
    "\u200e": "marca izquierda a derecha",
    "\u200f": "marca derecha a izquierda",
    "\u2060": "unión de palabras",
    "\u2061": "aplicación de función invisible",
    "\u2062": "multiplicación invisible",
    "\u2063": "separador invisible",
    "\u2064": "suma invisible",
    "\ufeff": "marca de orden de bytes",
    "\u00ad": "guion suave",
    "\u180e": "separador de vocal mongol",
}
ESPACIOS_RAROS = {
    "\u00a0": "espacio sin salto",
    "\u202f": "espacio estrecho sin salto",
    "\u2009": "espacio fino",
    "\u200a": "espacio muy fino",
    "\u2007": "espacio de cifra",
}


def cargar_lexico():
    with open(os.path.join(AQUI, "lexico.json"), encoding="utf-8") as f:
        return json.load(f)


def es_tag(c):
    return 0xE0000 <= ord(c) <= 0xE007F


def es_emoji(c):
    o = ord(c)
    return (0x1F300 <= o <= 0x1FAFF) or (0x2600 <= o <= 0x27BF) or (0x1F000 <= o <= 0x1F2FF)


def limpiar(texto):
    cambios = 0
    salida = []
    for c in texto:
        if c in INVISIBLES or es_tag(c):
            cambios += 1
            continue
        if c in ESPACIOS_RAROS:
            cambios += 1
            salida.append(" ")
            continue
        salida.append(c)
    return "".join(salida), cambios


def oraciones(texto):
    partes = re.split(r"(?<=[.!?])\s+|\n+", texto)
    return [p.strip() for p in partes if len(p.strip().split()) >= 2]


def revisar(texto, tipo, lex):
    hallazgos = []  # (gravedad, mensaje)
    bajo = texto.lower()

    # 1. Rastros mecanicos
    inv = [(c, INVISIBLES.get(c, "carácter de etiqueta Unicode")) for c in texto if c in INVISIBLES or es_tag(c)]
    if inv:
        nombres = sorted({n for _, n in inv})
        hallazgos.append(("ALTO", f"{len(inv)} caracteres invisibles ({', '.join(nombres)}). Usa --limpiar."))
    raros = [c for c in texto if c in ESPACIOS_RAROS]
    if raros:
        hallazgos.append(("MEDIO", f"{len(raros)} espacios no estándar. Usa --limpiar."))
    if "—" in texto:
        hallazgos.append(("ALTO", f"{texto.count(chr(0x2014))} guiones largos (—). Reescribe con coma, punto o paréntesis."))
    if "–" in texto:
        hallazgos.append(("MEDIO", f"{texto.count(chr(0x2013))} guiones medios (–)."))
    if "…" in texto:
        hallazgos.append(("BAJO", "Puntos suspensivos de un solo carácter (…). Mejor tres puntos."))
    if re.search(r"[“”‘’]", texto):
        hallazgos.append(("BAJO", "Comillas tipográficas inglesas. En español usa «» o comillas rectas."))
    vinetas = re.findall(r"^\s*[•▪►✓✔→➡️▸◆■]", texto, flags=re.M)
    if vinetas:
        hallazgos.append(("MEDIO", f"{len(vinetas)} viñetas o flechas decorativas al inicio de línea."))
    if "→" in texto:
        hallazgos.append(("MEDIO", "Flechas (→) dentro del texto."))

    # 2. Lexico
    for grupo, info in lex["grupos"].items():
        encontrados = [p for p in info["frases"] if re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", bajo)]
        if encontrados:
            hallazgos.append((info["gravedad"], f"{info['nombre']}: " + ", ".join(f"«{e}»" for e in encontrados)))

    # 3. Estructuras
    nox = len(re.findall(r"\bno (es|son|era|fue|se trata de)\b[^.?!\n]{1,80}[,;:.]\s*(es|son|era|fue|sino)\b", bajo))
    nox += len(re.findall(r"\bno (es|son)\b[^.?!\n]{1,80}\bsino\b", bajo))
    if nox > 1:
        hallazgos.append(("ALTO", f"El giro «no es X, es Y» aparece {nox} veces. Máximo una por texto."))
    triadas = re.findall(r"\b(\w+(?:ad|ivo|iva|ico|ica|ble|nte|oso|osa|ivos|ivas|icos|icas|bles|ntes|osos|osas|ores|oras)),\s+(\w+(?:ad|ivo|iva|ico|ica|ble|nte|oso|osa|ivos|ivas|icos|icas|bles|ntes|osos|osas|ores|oras))\s+y\s+(\w+(?:ad|ivo|iva|ico|ica|ble|nte|oso|osa|ivos|ivas|icos|icas|bles|ntes|osos|osas|ores|oras))\b", bajo)
    if triadas:
        hallazgos.append(("MEDIO", "Tríada de adjetivos: " + "; ".join(", ".join(t) for t in triadas[:3]) + ". Revisa si dice algo concreto."))
    lineas_cortas = [l for l in texto.splitlines() if 0 < len(l.split()) <= 4 and not l.strip().startswith("#")]
    if len(lineas_cortas) > 4:
        hallazgos.append(("MEDIO", f"{len(lineas_cortas)} líneas de remate muy cortas. Su estilo usa una o dos por texto."))

    # 4. Formato de LinkedIn
    hashtags = re.findall(r"#\w+", texto)
    if len(hashtags) > 3:
        hallazgos.append(("MEDIO", f"{len(hashtags)} hashtags. Máximo 3."))
    if tipo == "comentario" and hashtags:
        hallazgos.append(("MEDIO", "Los comentarios no llevan hashtags."))
    if re.search(r"https?://|www\.|\b\w+\.(com|co|org)/\S*", texto) and tipo == "publicacion":
        hallazgos.append(("MEDIO", "Hay un enlace en el cuerpo. Los enlaces van en el primer comentario."))
    emojis = [c for c in texto if es_emoji(c)]
    if emojis:
        primero = texto.strip()[:1]
        if primero and es_emoji(primero):
            hallazgos.append(("ALTO", "Empieza con un emoji."))
        if len(emojis) > 2:
            hallazgos.append(("MEDIO", f"{len(emojis)} emojis. Úsalos poco o nada."))
    if tipo == "comentario":
        primera = texto.strip().split("\n")[0].lower()
        for m in lex["aperturas_comentario"]:
            if primera.startswith(m):
                hallazgos.append(("ALTO", f"El comentario abre con una muletilla: «{m}». Entra directo con la idea."))

    # 5. Largo y ritmo
    palabras = len(re.findall(r"\b\w+\b", texto))
    if tipo == "publicacion" and not 120 <= palabras <= 220:
        hallazgos.append(("MEDIO", f"{palabras} palabras. Para publicaciones, entre 120 y 200."))
    if tipo == "comentario" and palabras > 110:
        hallazgos.append(("MEDIO", f"{palabras} palabras. Un comentario de 2 a 4 frases rara vez pasa de 90."))
    largos = [len(o.split()) for o in oraciones(texto)]
    if len(largos) >= 5:
        media = sum(largos) / len(largos)
        var = (sum((x - media) ** 2 for x in largos) / len(largos)) ** 0.5
        if media and var / media < 0.35:
            hallazgos.append(("BAJO", "Las oraciones tienen casi el mismo largo. Alterna frases largas y cortas."))
    if tipo == "publicacion" and "?" not in texto.strip().split("\n")[-1] and "?" not in texto[-300:]:
        hallazgos.append(("BAJO", "No cierra con una pregunta para el lector."))

    # 6. Datos que hay que confirmar
    if "{{" in texto:
        hallazgos.append(("ALTO", "Quedan datos por confirmar ({{...}}). Confírmalos antes de publicar."))
    for clave, aviso in lex["vigilar"].items():
        if clave in bajo:
            hallazgos.append(("ALTO", aviso))

    return hallazgos, palabras


PRIMERA_PERSONA = re.compile(r"\b(yo|me|mi|mis|conmigo|nosotros|nos|nuestro|nuestra|he|hice|aprend\w*|trabaj[eé]|dirig[ií]|i|my|we|our)\b", re.I)


def barra(v):
    n = int(round(v / 100 * 20))
    return "#" * n + "." * (20 - n)


def puntaje(texto, lex):
    """Cinco comprobaciones locales, de 0 a 100 (más alto = más humano)."""
    bajo = texto.lower()
    palabras = max(1, len(re.findall(r"\b\w+\b", texto)))
    res = {}
    # RITMO: variación del largo de las oraciones
    largos = [len(o.split()) for o in oraciones(texto)]
    if len(largos) >= 3:
        media = sum(largos) / len(largos)
        cv = ((sum((x - media) ** 2 for x in largos) / len(largos)) ** 0.5) / media if media else 0
        res["RITMO"] = min(100.0, cv / 0.6 * 100)
    else:
        res["RITMO"] = 70.0
    # CONCRECIÓN: cifras y nombres propios por cada 100 palabras
    cifras = len(re.findall(r"\d+", texto))
    propios = len(re.findall(r"(?<![.!?¿¡]\s)(?<!^)\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{2,}", texto, flags=re.M))
    densidad = (cifras + propios) / palabras * 100
    res["CONCRECIÓN"] = min(100.0, densidad / 3 * 100)
    # CATÁLOGO: frases del léxico por cada 100 palabras
    hits = 0
    for info in lex["grupos"].values():
        for f in info["frases"]:
            hits += len(re.findall(r"(?<!\w)" + re.escape(f) + r"(?!\w)", bajo))
    res["CATÁLOGO"] = max(0.0, 100 - hits / palabras * 100 * 40)
    # HUELLA: invisibles, guiones largos, comillas inglesas, puntos suspensivos de un carácter
    inv = sum(1 for c in texto if c in INVISIBLES or es_tag(c))
    huella = inv * 4 + texto.count("\u2014") * 2 + len(re.findall("[\u201c\u201d\u2018\u2019]", texto)) + texto.count("\u2026")
    res["HUELLA"] = max(0.0, 100 - huella / max(1, len(texto)) * 1000 * 25)
    # VOZ: primera persona y estructuras típicas
    voz = 60.0 if PRIMERA_PERSONA.search(texto) else 30.0
    nox = len(re.findall(r"\bno (es|son)\b[^.?!\n]{1,80}[,;:]\s*(es|son|sino)\b", bajo))
    tri = len(re.findall(r"\b\w+,\s+\w+\s+y\s+\w+\b", bajo))
    voz += 40 if nox <= 1 else 0
    voz -= 15 * max(0, tri - 1)
    res["VOZ"] = max(0.0, min(100.0, voz))
    valores = list(res.values())
    total = 0.6 * (sum(valores) / len(valores)) + 0.4 * min(valores)
    veredicto = "LISTO" if total >= 80 else ("REVISAR" if total >= 60 else "MARCADO")
    return res, total, veredicto


def main():
    ap = argparse.ArgumentParser(description="Revisión local de un borrador de LinkedIn (sin red).")
    ap.add_argument("archivo")
    ap.add_argument("--tipo", choices=["publicacion", "comentario"], default="publicacion")
    ap.add_argument("--comparar", help="otro borrador para comparar el puntaje")
    ap.add_argument("--limpiar", action="store_true", help="escribe una copia sin caracteres invisibles ni espacios raros")
    a = ap.parse_args()

    with open(a.archivo, encoding="utf-8") as f:
        texto = unicodedata.normalize("NFC", f.read())

    if a.limpiar:
        limpio, n = limpiar(texto)
        base, ext = os.path.splitext(a.archivo)
        destino = base + ".limpio" + (ext or ".txt")
        with open(destino, "w", encoding="utf-8") as f:
            f.write(limpio)
        print(f"Quité {n} caracteres. Copia limpia: {destino}")
        texto = limpio

    lex = cargar_lexico()
    hallazgos, palabras = revisar(texto, a.tipo, lex)
    res, total, veredicto = puntaje(texto, lex)
    orden = {"ALTO": 0, "MEDIO": 1, "BAJO": 2}
    hallazgos.sort(key=lambda h: orden[h[0]])
    print(f"Tipo: {a.tipo} · {palabras} palabras\n")
    for k, v in res.items():
        print(f"  {k:<11} {barra(v)} {v:5.1f}")
    print(f"  {'-' * 40}\n  {'PUNTAJE':<11} {barra(total)} {total:5.1f}  {veredicto}\n")
    print("  (Heurísticas locales, no un detector. Más alto = menos rastros mecánicos.)\n")
    if not hallazgos and not a.comparar:
        print("Sin hallazgos. Igual, la última lectura es tuya.")
        return 0
    for g, m in hallazgos:
        print(f"[{g}] {m}")
    if a.comparar:
        with open(a.comparar, encoding="utf-8") as f:
            _, t2, v2 = puntaje(unicodedata.normalize("NFC", f.read()), lex)
        print(f"\nComparación: {total:.1f} → {t2:.1f} ({t2 - total:+.1f}) {v2}")
    altos = sum(1 for g, _ in hallazgos if g == "ALTO")
    print(f"\n{altos} de prioridad alta. " + ("No está listo para programar." if altos else "Revisar lo marcado y decidir."))
    return 1 if altos else 0


if __name__ == "__main__":
    sys.exit(main())
