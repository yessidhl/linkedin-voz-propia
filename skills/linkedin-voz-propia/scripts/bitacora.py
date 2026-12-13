#!/usr/bin/env python3
"""Bitácora local de LinkedIn: historias, resultados, relaciones y prioridad de comentarios.

Guarda todo en archivos CSV dentro de la carpeta datos/ (o la que indiques con --datos).
Solo usa la biblioteca estándar y no abre conexiones de red.

Historias (para no repetir la misma anécdota):
  bitacora.py historia lista
  bitacora.py historia usar mi-historia --donde "comentario en un post de liderazgo"
  bitacora.py historia revisar --dias 7

Resultados (comparados a la misma edad):
  bitacora.py resultado agregar --fecha 2026-12-11 --tipo publicacion --formato imagen
      --tema marca --objetivo empleo --horas 24 --impresiones 28 --reacciones 0 --comentarios 0
  bitacora.py resultado informe

Relaciones (a quién no has vuelto a ver):
  bitacora.py persona agregar "Nombre Apellido" --relacion "1er grado, su tema" --fecha 2027-01-15
  bitacora.py persona pendientes --dias 14

Prioridad de comentarios (a partir de un CSV con posts candidatos):
  bitacora.py priorizar candidatos.csv
  Columnas: autor,grado,horas,reacciones,comentarios,tema,idioma,url
  tema: 2 = su tema central, 1 = cercano, 0 = lejano. grado: 1, 2 o 3.
"""
import argparse
import csv
import datetime as dt
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(os.path.dirname(AQUI), "datos")

CAMPOS = {
    "historias": ["clave", "resumen", "fuente"],
    "usos": ["fecha", "clave", "donde"],
    "resultados": ["fecha", "tipo", "formato", "tema", "objetivo", "horas", "impresiones", "reacciones", "comentarios", "compartidos", "nota"],
    "personas": ["nombre", "relacion", "ultima", "nota"],
}


def ruta(carpeta, nombre):
    return os.path.join(carpeta, nombre + ".csv")


def leer(carpeta, nombre):
    p = ruta(carpeta, nombre)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def escribir(carpeta, nombre, filas):
    os.makedirs(carpeta, exist_ok=True)
    with open(ruta(carpeta, nombre), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS[nombre])
        w.writeheader()
        for fila in filas:
            w.writerow({k: fila.get(k, "") for k in CAMPOS[nombre]})


def hoy():
    return dt.date.today().isoformat()


def fecha(s):
    return dt.date.fromisoformat(s)


# ---------- historias ----------
def historia(a):
    hs = leer(a.datos, "historias")
    usos = leer(a.datos, "usos")
    if a.accion == "lista":
        ultimo = {}
        for u in usos:
            ultimo[u["clave"]] = max(ultimo.get(u["clave"], ""), u["fecha"])
        for h in sorted(hs, key=lambda h: ultimo.get(h["clave"], "")):
            print(f"- {h['clave']:<22} última vez: {ultimo.get(h['clave'], 'nunca'):<10}  {h['resumen']}")
    elif a.accion == "usar":
        if not any(h["clave"] == a.clave for h in hs):
            print(f"No existe la historia «{a.clave}». Agrégala primero con: historia agregar")
            return 1
        recientes = [u for u in usos if u["clave"] == a.clave and (dt.date.today() - fecha(u["fecha"])).days < 7]
        if recientes:
            print(f"OJO: «{a.clave}» ya se usó esta semana ({recientes[-1]['fecha']}, {recientes[-1]['donde']}). Elige otra.")
            return 1
        usos.append({"fecha": a.fecha or hoy(), "clave": a.clave, "donde": a.donde or ""})
        escribir(a.datos, "usos", usos)
        print(f"Anotado: «{a.clave}».")
    elif a.accion == "agregar":
        hs.append({"clave": a.clave, "resumen": a.resumen or "", "fuente": a.fuente or ""})
        escribir(a.datos, "historias", hs)
        print(f"Historia agregada: «{a.clave}».")
    elif a.accion == "revisar":
        limite = dt.date.today() - dt.timedelta(days=a.dias)
        r = [u for u in usos if fecha(u["fecha"]) >= limite]
        if not r:
            print(f"Ninguna historia usada en los últimos {a.dias} días.")
        for u in r:
            print(f"- {u['fecha']}  {u['clave']:<22} {u['donde']}")
    return 0


# ---------- resultados ----------
def tramo(h):
    h = float(h or 0)
    if h <= 30:
        return "24 h"
    if h <= 96:
        return "3 días"
    if h <= 200:
        return "7 días"
    return "más de 7 días"


def resultado(a):
    rs = leer(a.datos, "resultados")
    if a.accion == "agregar":
        rs.append({k: getattr(a, k, "") or "" for k in CAMPOS["resultados"]})
        escribir(a.datos, "resultados", rs)
        print("Resultado anotado.")
        return 0
    if not rs:
        print("Aún no hay resultados.")
        return 0
    seguidores = a.seguidores
    print(f"{'fecha':<11}{'tipo':<12}{'formato':<10}{'edad':<14}{'impr.':>7}{'interac.':>9}{'% seg.':>8}  tema / objetivo")
    for r in sorted(rs, key=lambda r: r["fecha"]):
        imp = int(r["impresiones"] or 0)
        inter = sum(int(r.get(k) or 0) for k in ("reacciones", "comentarios", "compartidos"))
        tasa = f"{inter / imp * 100:.1f}%" if imp else "-"
        alc = f"{imp / seguidores * 100:.1f}%" if seguidores else "-"
        print(f"{r['fecha']:<11}{r['tipo']:<12}{r['formato']:<10}{tramo(r['horas']):<14}{imp:>7}{tasa:>9}{alc:>8}  {r['tema']} / {r['objetivo']}")
    print("\nPromedio de impresiones por grupo (solo se comparan registros de la misma edad):")
    for campo in ("tipo", "formato", "tema", "objetivo"):
        grupos = {}
        for r in rs:
            grupos.setdefault((tramo(r["horas"]), r[campo] or "-"), []).append(int(r["impresiones"] or 0))
        lineas = [f"{t} · {v}: {sum(x)/len(x):.0f} (n={len(x)})" for (t, v), x in sorted(grupos.items()) if len(x) >= 1]
        print(f"  {campo}: " + " | ".join(lineas))
    objetivos = {}
    for r in rs:
        if r["tipo"] == "publicacion":
            objetivos[r["objetivo"] or "-"] = objetivos.get(r["objetivo"] or "-", 0) + 1
    if objetivos:
        print("\nBalance de objetivos en publicaciones: " + ", ".join(f"{k} {v}" for k, v in objetivos.items()))
    print("Recuerda: con pocos registros, esto es una pista, no una conclusión.")
    return 0


# ---------- personas ----------
def persona(a):
    ps = leer(a.datos, "personas")
    if a.accion == "agregar":
        for p in ps:
            if p["nombre"].lower() == a.nombre.lower():
                p["ultima"] = a.fecha or hoy()
                if a.relacion:
                    p["relacion"] = a.relacion
                if a.nota:
                    p["nota"] = a.nota
                break
        else:
            ps.append({"nombre": a.nombre, "relacion": a.relacion or "", "ultima": a.fecha or hoy(), "nota": a.nota or ""})
        escribir(a.datos, "personas", ps)
        print(f"Anotado: {a.nombre}.")
    elif a.accion == "pendientes":
        limite = dt.date.today() - dt.timedelta(days=a.dias)
        r = [p for p in ps if not p["ultima"] or fecha(p["ultima"]) < limite]
        if not r:
            print(f"Todos tuvieron alguna interacción en los últimos {a.dias} días.")
        for p in sorted(r, key=lambda p: p["ultima"] or ""):
            print(f"- {p['nombre']:<28} última: {p['ultima'] or 'nunca':<10}  {p['relacion']}  {p['nota']}")
    elif a.accion == "lista":
        for p in sorted(ps, key=lambda p: p["ultima"] or "", reverse=True):
            print(f"- {p['nombre']:<28} última: {p['ultima'] or 'nunca':<10}  {p['relacion']}")
    return 0


# ---------- priorizar ----------
def priorizar(a):
    with open(a.archivo, encoding="utf-8", newline="") as f:
        filas = list(csv.DictReader(f))
    puntuadas = []
    for r in filas:
        horas = float(r.get("horas") or 24)
        reac = float(r.get("reacciones") or 0)
        com = float(r.get("comentarios") or 0)
        tema = float(r.get("tema") or 0)
        grado = int(r.get("grado") or 3)
        alcance = math.log10(reac + 10) / math.log10(5000)          # posts grandes llegan lejos
        frescura = max(0.0, 1 - horas / 48)                          # temprano es mejor
        hueco = 1.0 if com <= 30 else max(0.2, 30 / com)             # que el comentario todavía se vea
        relacion = {1: 1.0, 2: 0.8, 3: 0.6}.get(grado, 0.6)
        puntos = 100 * (0.35 * min(alcance, 1) + 0.25 * frescura + 0.15 * hueco + 0.25 * (tema / 2)) * (0.8 + 0.2 * relacion)
        if tema == 0:
            puntos *= 0.4
        puntuadas.append((puntos, r))
    for p, r in sorted(puntuadas, key=lambda x: -x[0]):
        print(f"{p:5.1f}  {r.get('autor','?'):<28} {r.get('horas','?')} h · {r.get('reacciones','?')} reac · {r.get('comentarios','?')} com · {r.get('idioma','')}  {r.get('url','')}")
    print("\nPrioriza arriba: post grande de su tema, reciente y con espacio para que el comentario se vea.")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--datos", default=DATOS)
    sub = ap.add_subparsers(dest="cmd", required=True)

    h = sub.add_parser("historia")
    h.add_argument("accion", choices=["lista", "usar", "agregar", "revisar"])
    h.add_argument("clave", nargs="?")
    h.add_argument("--donde")
    h.add_argument("--resumen")
    h.add_argument("--fuente")
    h.add_argument("--fecha")
    h.add_argument("--dias", type=int, default=7)

    r = sub.add_parser("resultado")
    r.add_argument("accion", choices=["agregar", "informe"])
    for c in CAMPOS["resultados"]:
        r.add_argument("--" + c)
    r.add_argument("--seguidores", type=int, default=0)

    p = sub.add_parser("persona")
    p.add_argument("accion", choices=["agregar", "pendientes", "lista"])
    p.add_argument("nombre", nargs="?")
    p.add_argument("--relacion")
    p.add_argument("--fecha")
    p.add_argument("--nota")
    p.add_argument("--dias", type=int, default=14)

    q = sub.add_parser("priorizar")
    q.add_argument("archivo")

    a = ap.parse_args()
    return {"historia": historia, "resultado": resultado, "persona": persona, "priorizar": priorizar}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
