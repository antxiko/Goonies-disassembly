#!/usr/bin/env python3
"""Le pega ?v=<ocho hex del contenido> a las imagenes del propio sitio en los .md.

Sin esto, republicar una imagen CON EL MISMO NOMBRE no le llega a quien ya la
tenia vista: el navegador sirve la que guardo y no vuelve a pedirla. La marca
sale del CONTENIDO (sha1), no de la fecha: mientras la imagen no cambie, la URL
no cambia y la cache sigue valiendo. Antes lo hacia md2html.py al convertir; con
Jekyll se hace en el .md, justo antes de construir (make web).

Uso: marca_versiones.py <docs>
"""
import hashlib
import os
import re
import sys


def marca(carpeta, src):
    if src.startswith(("http", "data:", "#")):
        return src
    base = src.split("?")[0]
    fich = os.path.normpath(os.path.join(carpeta, base))
    if not os.path.isfile(fich):
        return src
    with open(fich, "rb") as f:
        return "%s?v=%s" % (base, hashlib.sha1(f.read()).hexdigest()[:8])


def main(docs):
    n = 0
    for raiz, dirs, ficheros in os.walk(docs):
        dirs[:] = [d for d in dirs if not d.startswith("_")]
        for fn in ficheros:
            if not fn.endswith(".md"):
                continue
            p = os.path.join(raiz, fn)
            with open(p, encoding="utf-8", newline="") as f:
                t = f.read()

            def md(m):
                return m.group(1) + marca(raiz, m.group(2)) + ")"

            def html(m):
                return m.group(1) + marca(raiz, m.group(2)) + '"'
            t2 = re.sub(r"(!\[[^\]]*\]\()([^)\s]+\.(?:png|gif|jpg))(?:\?v=[0-9a-f]+)?\)", md, t)
            t2 = re.sub(r'(<img src=")([^"]+\.(?:png|gif|jpg))(?:\?v=[0-9a-f]+)?"', html, t2)
            if t2 != t:
                n += 1
                with open(p, "w", encoding="utf-8", newline="") as f:
                    f.write(t2)
    print("  marca_versiones: %d paginas" % n)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "docs")
