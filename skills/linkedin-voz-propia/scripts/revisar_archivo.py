#!/usr/bin/env python3
"""Revisa los metadatos de imágenes, PDF y videos antes de subirlos a LinkedIn.

Solo informa; no modifica ningún archivo. Solo usa la biblioteca estándar
y no abre conexiones de red.
Uso:
  python3 revisar_archivo.py imagen.png carrusel.pdf video.mp4
"""
import re
import sys

MARCAS = [
    (rb"c2pa", "Credenciales de contenido (C2PA): LinkedIn puede mostrar la etiqueta «CR»."),
    (rb"jumbf|jumd", "Bloque JUMBF (contenedor de credenciales de contenido)."),
    (rb"contentcredentials|content credentials", "Mención de credenciales de contenido."),
    (rb"trainedalgorithmicmedia|compositewithtrainedalgorithmicmedia", "Etiqueta IPTC de contenido generado con IA."),
    (rb"anthropic|\bclaude\b", "Mención de Anthropic o Claude en los metadatos."),
    (rb"openai|chatgpt|dall-e|dall\xc2\xb7e|\bsora\b", "Mención de OpenAI, ChatGPT, DALL-E o Sora."),
    (rb"midjourney", "Mención de Midjourney."),
    (rb"firefly", "Mención de Adobe Firefly."),
    (rb"gemini|imagen 3|imagen 4|synthid", "Mención de Google Gemini, Imagen o SynthID."),
    (rb"stable diffusion|stability ai", "Mención de Stable Diffusion."),
    (rb"canva", "Mención de Canva (no es un problema, solo informativo)."),
    (rb"headlesschrome|skia/pdf", "Generado con Chrome sin interfaz (no menciona IA; informativo)."),
]

CAMPOS_PDF = [b"/Creator", b"/Producer", b"/Author", b"/Title"]


def tipo(datos):
    if datos[:8] == b"\x89PNG\r\n\x1a\n":
        return "PNG"
    if datos[:3] == b"\xff\xd8\xff":
        return "JPEG"
    if datos[:5] == b"%PDF-":
        return "PDF"
    if datos[4:8] == b"ftyp":
        return "MP4/MOV"
    if datos[:4] == b"RIFF" and datos[8:12] == b"WEBP":
        return "WEBP"
    return "desconocido"


def bloques_png(datos):
    nombres = []
    i = 8
    while i + 8 <= len(datos):
        largo = int.from_bytes(datos[i:i + 4], "big")
        nombre = datos[i + 4:i + 8].decode("latin-1", "replace")
        nombres.append(nombre)
        i += 12 + largo
        if nombre == "IEND":
            break
    return nombres


def revisar(ruta):
    with open(ruta, "rb") as f:
        datos = f.read()
    t = tipo(datos)
    bajo = datos.lower()
    avisos = []

    for patron, mensaje in MARCAS:
        if re.search(patron, bajo):
            avisos.append(mensaje)

    extra = []
    if t == "PNG":
        meta = [n for n in bloques_png(datos) if n in ("tEXt", "iTXt", "zTXt", "eXIf", "caBX")]
        if meta:
            extra.append("Bloques de metadatos: " + ", ".join(sorted(set(meta))))
        if "caBX" in meta:
            avisos.append("Bloque caBX: credenciales de contenido incrustadas en el PNG.")
    if t == "JPEG":
        if b"Exif\x00\x00" in datos[:65536]:
            extra.append("Tiene datos EXIF.")
        if b"http://ns.adobe.com/xap/1.0/" in datos[:131072]:
            extra.append("Tiene datos XMP.")
    if t == "PDF":
        for campo in CAMPOS_PDF:
            m = re.search(re.escape(campo) + rb"\s*\(([^)]{0,200})\)", datos)
            if m:
                extra.append(campo.decode() + ": " + m.group(1).decode("latin-1", "replace"))
    if t == "MP4/MOV" and re.search(rb"uuid.{0,40}c2pa|c2pa", bajo):
        extra.append("El video trae una caja de credenciales de contenido.")

    graves = [a for a in avisos if "informativo" not in a]
    return t, avisos, extra, graves


def main(rutas):
    if not rutas:
        print(__doc__)
        return 2
    hay_graves = False
    for ruta in rutas:
        try:
            t, avisos, extra, graves = revisar(ruta)
        except OSError as e:
            print(f"== {ruta}: no se pudo leer ({e})")
            continue
        print(f"== {ruta} ({t})")
        for x in extra:
            print(f"   · {x}")
        if not avisos:
            print("   Sin rastros conocidos de IA ni credenciales de contenido.")
        for a in avisos:
            print(f"   [{'AVISO' if a in graves else 'INFO'}] {a}")
        hay_graves = hay_graves or bool(graves)
    if hay_graves:
        print("\nHay archivos con rastros. Revísalos antes de subirlos y decide qué hacer.")
    print("Nota: una marca de agua invisible dentro de los píxeles (como SynthID) no se ve en los metadatos.")
    return 1 if hay_graves else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
