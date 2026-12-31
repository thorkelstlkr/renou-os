"""Prepara todos los gráficos finales de Renou OS 1.0 Talaiot.

Lee grafica/originales/ y grafica/marca/, y escribe en grafica/final/:
  talaiot/      emblema del talaiot con fondo transparente (1024, 512, 256)
  fondos/       fondos de escritorio recortados a cada proporción de pantalla
  arranque/     fondo de GRUB y de la pantalla de entrada, muestra de Plymouth
  iconos/       iconos de Renou OS, del asistente y de Jocs de Renou en PNG
  diapositivas/ diapositivas del instalador SIN texto (el texto va en QML
                para poder traducirlo al castellano y al inglés)
  muestras/     diapositivas con su título en catalán y hoja-de-muestra.jpg
Uso: python preparar.py <carpeta grafica>
"""
import os
import sys

import cairosvg
from PIL import Image, ImageDraw, ImageFilter, ImageFont

G = sys.argv[1]
ORI, MARCA, FIN = (os.path.join(G, d) for d in ("originales", "marca", "final"))
VEC = os.path.join(G, "vectores")
AZUL, BLANCO, NEGRO, AMARILLO = "#0B3C5D", "#F7F4EC", "#161616", "#FFD23F"

for d in ("talaiot", "fondos", "arranque", "iconos", "diapositivas", "muestras"):
    os.makedirs(os.path.join(FIN, d), exist_ok=True)


def fuente(nombre, tam, **ejes):
    f = ImageFont.truetype(os.path.join(MARCA, "fuentes", nombre), tam)
    valores = [ejes.get(a["name"].decode() if isinstance(a["name"], bytes) else a["name"],
                        a["default"]) for a in f.get_variation_axes()]
    f.set_variation_by_axes(valores)
    return f


def titulo(tam):
    return fuente("Unbounded.ttf", tam, Weight=800)


def texto(tam, peso=450):
    return fuente("DMSans.ttf", tam, Weight=peso, **{"Optical size": 14})


def svg_png(svg, ancho=None, alto=None):
    from io import BytesIO
    buf = BytesIO()
    cairosvg.svg2png(url=svg, write_to=buf, output_width=ancho, output_height=alto)
    return Image.open(BytesIO(buf.getvalue())).convert("RGBA")


def recorte(im, prop, alinear=0.5):
    """Recorta im a la proporción prop (ancho/alto); alinear 0=izq, 1=der."""
    w, h = im.size
    if w / h > prop:
        nw = round(h * prop)
        x = round((w - nw) * alinear)
        return im.crop((x, 0, x + nw, h))
    nh = round(w / prop)
    y = round((h - nh) / 2)
    return im.crop((0, y, w, y + nh))


def a_medida(im, w, h, alinear=0.5):
    return recorte(im, w / h, alinear).resize((w, h), Image.LANCZOS)


# --- Emblema del talaiot con fondo transparente -----------------------------
ori = Image.open(os.path.join(ORI, "talaiot", "talaiot-elegido.jpg")).convert("RGB")
w, h = ori.size
# blanco conectado con el borde = fondo; se busca con relleno desde las esquinas
blanco = ori.convert("L").point(lambda v: 255 if v > 225 else 0)
for esquina in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
    ImageDraw.floodfill(blanco, esquina, 128)
fondo = blanco.point(lambda v: 255 if v == 128 else 0)
# borde suave: en una franja junto al aro azul, alfa según lo oscuro del píxel
franja = fondo.filter(ImageFilter.MaxFilter(7))
lum = ori.convert("L")
alfa = Image.new("L", (w, h), 255)
pa, pf, pb, pl = alfa.load(), fondo.load(), franja.load(), lum.load()
aro = 60  # luminancia aproximada del aro azul
for y in range(h):
    for x in range(w):
        if pf[x, y]:
            pa[x, y] = 0
        elif pb[x, y]:
            pa[x, y] = max(0, min(255, round((255 - pl[x, y]) * 255 / (255 - aro))))
emb = ori.convert("RGBA")
emb.putalpha(alfa)
# en la franja, el color pasa a ser el del aro para que no quede halo blanco
color_aro = Image.new("RGBA", (w, h), (17, 61, 94, 255))
emb = Image.composite(emb, Image.merge("RGBA", (*color_aro.split()[:3], alfa)),
                      Image.eval(franja, lambda v: 255 - v))
emb = emb.crop(emb.getbbox())
lado = max(emb.size)
cuadro = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
cuadro.alpha_composite(emb, ((lado - emb.width) // 2, (lado - emb.height) // 2))
for s in (1024, 512, 256):
    cuadro.resize((s, s), Image.LANCZOS).save(os.path.join(FIN, "talaiot", f"talaiot-{s}.png"))
emblema = cuadro

# --- Fondos de escritorio ---------------------------------------------------
pano = Image.open(os.path.join(ORI, "fondos", "principal-elegido-panoramico.jpg")).convert("RGB")
noche = Image.open(os.path.join(ORI, "fondos", "nocturno-elegido.jpg")).convert("RGB")
mini = svg_png(os.path.join(VEC, "fondo-minimalista.svg"), alto=1440).convert("RGB")
tamanos = ((1920, 1080), (1920, 1200), (1366, 768), (2560, 1440))
for nombre, im, al in (("principal", pano, 1.0), ("nocturno", noche, 1.0), ("minimalista", mini, 0.75)):
    for tw, th in tamanos:
        if nombre == "principal" and tw > 1963:
            continue  # el original no da para 2560 sin perder calidad
        a_medida(im, tw, th, al).save(os.path.join(FIN, "fondos", f"{nombre}-{tw}x{th}.jpg"), quality=92)
a_medida(pano, 2560, 1080, 1.0).save(os.path.join(FIN, "fondos", "principal-2560x1080.jpg"), quality=92)

# --- Arranque: GRUB, pantalla de entrada y Plymouth -------------------------
arr = svg_png(os.path.join(VEC, "fondo-arranque.svg"), alto=1200).convert("RGB")
for tw, th in ((1920, 1080), (1920, 1200)):
    a_medida(arr, tw, th, 0.85).save(os.path.join(FIN, "arranque", f"fondo-arranque-{tw}x{th}.png"))
logo = svg_png(os.path.join(MARCA, "logo-renou-os.svg"), ancho=520)
ply = Image.new("RGBA", (1920, 1080), AZUL)
e = emblema.resize((400, 400), Image.LANCZOS)
ply.alpha_composite(e, ((1920 - 400) // 2, 250))
ply.alpha_composite(logo, ((1920 - logo.width) // 2, 700))
ply.convert("RGB").save(os.path.join(FIN, "arranque", "muestra-plymouth.png"))
# muestra de GRUB con un menú de ejemplo encima del fondo
grub = Image.open(os.path.join(FIN, "arranque", "fondo-arranque-1920x1080.png")).convert("RGBA")
dg = ImageDraw.Draw(grub)
grub.alpha_composite(emblema.resize((170, 170), Image.LANCZOS), (875, 150))
opciones = ["Renou OS 1.0 Talaiot (en viu)", "Renou OS 1.0 Talaiot (mode segur)",
            "Instal·lar Renou OS", "Comprovar la memòria"]
for i, op in enumerate(opciones):
    y = 420 + i * 70
    if i == 0:
        dg.rounded_rectangle((610, y - 12, 1310, y + 48), 14, fill=AMARILLO)
    dg.text((650, y), op, font=texto(30, 600), fill=NEGRO if i == 0 else BLANCO)
grub.convert("RGB").save(os.path.join(FIN, "arranque", "muestra-grub.png"))

# --- Iconos -------------------------------------------------------------------
for nombre, svg in (("renou-os", os.path.join(MARCA, "icono-renou-os.svg")),
                    ("asistente", os.path.join(VEC, "icono-asistente.svg")),
                    ("jocs", os.path.join(VEC, "icono-jocs.svg"))):
    for s in (16, 24, 32, 48, 64, 128, 256, 512):
        svg_png(svg, s, s).save(os.path.join(FIN, "iconos", f"{nombre}-{s}.png"))

# --- Diapositivas del instalador -------------------------------------------
DIAPOS = [
    ("01-benvinguda", "Benvinguts a Renou OS", "El sistema lliure i gratuït per a les associacions de Mallorca."),
    ("02-gestio", "Gestiona l'associació", "Socis, quotes, comptabilitat, subvencions i actes amb IAQ-Gest."),
    ("03-radio", "Fes ràdio", "RIARS: programació, falques i emissió en directe per Internet."),
    ("04-oficina", "Oficina i tràmits", "LibreOffice, AutoFirma i accés directe als tràmits del Govern i l'ATIB."),
    ("05-disseny", "Disseny i xarxes", "Cartells, revistes i publicacions amb GIMP, Inkscape i Scribus."),
    ("06-jocs", "Jocs amb sabor mallorquí", "Els jocs de renou.org/jocs, a un clic des del menú."),
    ("07-copies", "Còpies i núvol", "Els teus documents segurs: còpies automàtiques, Syncthing i Google Drive."),
    ("08-comunitat", "Comunitat Renou", "L'agenda, l'ocupació i la xarxa d'entitats de Mallorca, sempre a mà."),
]
miniaturas = []
for nombre, tit, sub in DIAPOS:
    im = Image.open(os.path.join(ORI, "diapositivas", f"{nombre}.jpg")).convert("RGB")
    im = im.resize((1600, 900), Image.LANCZOS)
    im.save(os.path.join(FIN, "diapositivas", f"{nombre}.jpg"), quality=92)
    # muestra con el título como lo pondrá el instalador: tarjeta crema arriba a la izquierda
    m = im.convert("RGBA")
    capa = Image.new("RGBA", m.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    ft, fs = titulo(46), texto(26)
    tw = max(d.textlength(tit, font=ft), d.textlength(sub, font=fs))
    d.rounded_rectangle((48, 44, 48 + tw + 72, 44 + 150), 26, fill=(247, 244, 236, 236))
    d.text((84, 70), tit, font=ft, fill=NEGRO)
    d.text((84, 140), sub, font=fs, fill="#3B3A36")
    m.alpha_composite(capa)
    m.convert("RGB").save(os.path.join(FIN, "muestras", f"{nombre}.jpg"), quality=90)
    miniaturas.append(m.convert("RGB"))

# --- Hoja de muestra para revisar todo de un vistazo --------------------------
HW = 2400
hoja = Image.new("RGB", (HW, 4200), "#FFFFFF")
dh = ImageDraw.Draw(hoja)
y = 60
dh.text((60, y), "Renou OS 1.0 Talaiot — part gràfica", font=titulo(56), fill=NEGRO)
y += 130


def rotulo(txt, x, yy):
    dh.text((x, yy), txt, font=texto(30, 600), fill="#4D4838")


def pega(im, x, yy, ancho):
    im = im.convert("RGBA")
    im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    hoja.paste(im, (x, yy), im)
    return im.height


rotulo("Logotip i icones", 60, y)
y += 50
pega(svg_png(os.path.join(MARCA, "logo-renou-os.svg"), ancho=900), 60, y, 900)
x = 1040
for n in ("renou-os", "asistente", "jocs"):
    hoja.paste(Image.open(os.path.join(FIN, "iconos", f"{n}-256.png")).convert("RGBA"), (x, y),
               Image.open(os.path.join(FIN, "iconos", f"{n}-256.png")).convert("RGBA"))
    for i, s in enumerate((48, 24, 16)):
        ic = Image.open(os.path.join(FIN, "iconos", f"{n}-{s}.png")).convert("RGBA")
        hoja.paste(ic, (x + i * 70, y + 280), ic)
    x += 330
y += 400

rotulo("Talaiot (imatge de la versió) i arrencada", 60, y)
y += 50
fila = y
pega(emblema, 60, fila, 520)
pega(Image.open(os.path.join(FIN, "arranque", "muestra-plymouth.png")), 640, fila, 840)
pega(Image.open(os.path.join(FIN, "arranque", "muestra-grub.png")), 1520, fila, 820)
y += 600

rotulo("Fons d'escriptori: principal, nocturn i minimalista", 60, y)
y += 50
for i, n in enumerate(("principal", "nocturno", "minimalista")):
    pega(Image.open(os.path.join(FIN, "fondos", f"{n}-1920x1080.jpg")), 60 + i * 780, y, 740)
y += 470

rotulo("Diapositives de l'instal·lador (el text el posa l'instal·lador, traduïble)", 60, y)
y += 50
for i, m in enumerate(miniaturas):
    pega(m, 60 + (i % 2) * 1160, y + (i // 2) * 680, 1120)
y += 4 * 680
hoja = hoja.crop((0, 0, HW, y + 20))
hoja.save(os.path.join(FIN, "muestras", "hoja-de-muestra.jpg"), quality=85)
print("preparado")
