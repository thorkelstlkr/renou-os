#!/usr/bin/env python3
"""Icono del sistema (renou-os): el bocadillo amarillo de Renou con «Renou» y «OS»
en dos líneas, para que se lea en tamaños de icono. Escribe grafica/final/iconos/renou-os-N.png."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

G = Path(__file__).resolve().parents[1]
AMARILLO, NEGRO = (0xFF, 0xD2, 0x3F, 255), (0x16, 0x16, 0x16, 255)

def fuente(tam):
    f = ImageFont.truetype(str(G / "marca/fuentes/Unbounded.ttf"), tam)
    try:
        f.set_variation_by_axes([900])
    except Exception:
        pass
    return f

def dibuja(S=2048):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m = S * 0.04
    abajo = S * 0.80
    d.rounded_rectangle([m, m, S - m, abajo], radius=S * 0.16, fill=AMARILLO)
    # Cola del bocadillo, abajo a la izquierda como en el logo
    d.polygon([(S * 0.20, abajo - 2), (S * 0.42, abajo - 2), (S * 0.17, S - m)], fill=AMARILLO)
    def linea(txt, cy, ancho_max):
        t = int(S * 0.5)
        while True:
            f = fuente(t)
            x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=f)
            if x1 - x0 <= ancho_max:
                break
            t -= 8
        d.text(((S - (x1 - x0)) / 2 - x0, cy - (y1 - y0) / 2 - y0), txt, font=f, fill=NEGRO)
    centro = (m + abajo) / 2
    linea("Renou", centro - S * 0.16, S * 0.76)
    linea("OS", centro + S * 0.17, S * 0.76)
    return im

if __name__ == "__main__":
    big = dibuja()
    out = G / "final/iconos"
    for n in (16, 24, 32, 48, 64, 128, 256, 512):
        big.resize((n, n), Image.LANCZOS).save(out / f"renou-os-{n}.png")
    big.resize((1024, 1024), Image.LANCZOS).save(G / "marca/png/icono-sistema-1024.png")
    print("ok")
