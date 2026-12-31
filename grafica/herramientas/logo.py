"""Genera el logo de Renou OS (bocadillo amarillo de Renou) en SVG con trazados.

Copia la geometría del logo de renou.org (.logo-bub): Unbounded 900,
espaciado -0,035 em, relleno .21/.38/.28 em, esquinas .38 em y cola
abajo a la izquierda. Uso: python logo.py <fuente.ttf> <carpeta_salida>
"""
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont, OverlapMode
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

AMARILLO, NEGRO = "#FFD23F", "#161616"
fuente, salida = sys.argv[1], sys.argv[2]
f = instantiateVariableFont(TTFont(fuente), {"wght": 900}, overlap=OverlapMode.REMOVE)
upm = f["head"].unitsPerEm
cmap, gs, hmtx = f.getBestCmap(), f.getGlyphSet(), f["hmtx"]
asc, desc = f["hhea"].ascent, -f["hhea"].descent


def texto(cadena, s, x0, base, tracking=-0.035, esp=None):
    """Trazado SVG del texto a tamaño s (px) desde x0 y línea base 'base'."""
    k = s / upm
    trazos = []  # un trazado por letra: con espaciado negativo se solapan
    x = x0
    for i, ch in enumerate(cadena):
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, base)))
        if pen.getCommands():
            trazos.append(pen.getCommands())
        x += hmtx[g][0] * k + (tracking * s if i < len(cadena) - 1 else 0)
        if esp and ch == " ":
            x += esp * s
    return trazos, x - x0


def ancho(cadena, s, tracking=-0.035):
    return texto(cadena, s, 0, 0, tracking)[1]


def bocadillo(cadena, s=100, cola=True, margen=None):
    pt, pl, pb = .21 * s, .38 * s, .28 * s
    w = ancho(cadena, s) + 2 * pl
    h = pt + s + pb
    r = .38 * s
    m = margen if margen is not None else .1 * s
    cola_h = .39 * s if cola else 0
    W, H = w + 2 * m, h + cola_h + 2 * m
    # línea base: line-height 1 => media interlínea = (s - (asc+desc)*k)/2
    k = s / upm
    base = m + pt + (s - (asc + desc) * k) / 2 + asc * k
    d, _ = texto(cadena, s, m + pl, base)
    partes = [f'<rect x="{m:.2f}" y="{m:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r:.2f}" fill="{AMARILLO}"/>']
    if cola:
        cx, cy, cw = m + min(.82 * s, .22 * w), m + h - 1, .56 * s
        partes.append(f'<polygon points="{cx:.2f},{cy:.2f} {cx+cw:.2f},{cy:.2f} {cx+.125*cw:.2f},{cy+cola_h:.2f}" fill="{AMARILLO}"/>')
    partes += [f'<path d="{t}" fill="{NEGRO}"/>' for t in d]
    return W, H, partes


def guardar(nombre, W, H, partes):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.2f} {H:.2f}" '
           f'width="{W:.0f}" height="{H:.0f}">\n' + "\n".join(partes) + "\n</svg>\n")
    with open(os.path.join(salida, nombre), "w") as fh:
        fh.write(svg)


os.makedirs(salida, exist_ok=True)
for nombre, cad in (("logo-renou-os.svg", "Renou OS"),):
    guardar(nombre, *bocadillo(cad))

# Icono cuadrado: bocadillo con "R", centrado, para barra, menú y favicon.
W, H, partes = bocadillo("R", s=100, margen=0)
lado = max(W, H) * 1.12
dx, dy = (lado - W) / 2, (lado - H) / 2
guardar("icono-renou-os.svg", lado, lado, [f'<g transform="translate({dx:.2f},{dy:.2f})">'] + partes + ["</g>"])
print("hecho")
