"""Maquetas del escritorio de Renou OS (Cinnamon al estilo de Linux Mint).

No es una captura real: es un dibujo para decidir el aspecto antes de construir.
Uso: python maqueta.py <carpeta grafica> <iconos Mint-Y> <iconos de programas> <salida>
  <iconos Mint-Y>       .../usr/share/icons/Mint-Y (del paquete mint-y-icons)
  <iconos de programas> carpeta con iaq-gest.png, riars.png y artcraft.png
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

G, MINT, PROG, SAL = sys.argv[1:5]
os.makedirs(SAL, exist_ok=True)
W, H, PANEL = 1920, 1080, 46
AMARILLO, NEGRO, AZUL, TURQ = "#FFD23F", "#161616", "#0B3C5D", "#1FA2A6"
FUENTES = os.path.join(G, "marca", "fuentes")


def fuente(nombre, tam, peso):
    f = ImageFont.truetype(os.path.join(FUENTES, nombre), tam)
    ejes = {"Weight": peso, "Optical size": 14}
    f.set_variation_by_axes([ejes.get(a["name"].decode() if isinstance(a["name"], bytes)
                                      else a["name"], a["default"]) for a in f.get_variation_axes()])
    return f


def ui(t, p=450):
    return fuente("DMSans.ttf", t, p)


def tit(t, p=800):
    return fuente("Unbounded.ttf", t, p)


RUTAS = {
    "firefox": "apps/96@2x/firefox.png", "nemo": "places/96@2x/nemo.png",
    "home": "places/96@2x/user-home.png", "trash": "places/96@2x/user-trash.png",
    "writer": "apps/96@2x/libreoffice-writer.png", "calc": "apps/96@2x/libreoffice-calc.png",
    "impress": "apps/96@2x/libreoffice-impress.png", "terminal": "apps/96@2x/org.gnome.Terminal.png",
    "thunderbird": "apps/96@2x/thunderbird.png", "chromium": "apps/96@2x/chromium.png",
    "telegram": "apps/96@2x/telegram-desktop.png", "whatsapp": "apps/96@2x/whatsapp.png",
    "gimp": "apps/96@2x/gimp.png", "inkscape": "apps/96@2x/inkscape.png",
    "scribus": "apps/96@2x/scribus.png", "audacity": "apps/96@2x/audacity.png",
    "keepassxc": "apps/96@2x/keepassxc.png", "timeshift": "apps/96@2x/timeshift.png",
    "dejadup": "apps/96@2x/deja-dup.png", "syncthing": "apps/96@2x/syncthing.png",
    "goa": "apps/96@2x/goa-panel.png", "software": "apps/96@2x/mintinstall.png",
    "update": "apps/96@2x/mintupdate.png", "kdenlive": "apps/96@2x/kdenlive.png",
    "obs": "apps/96@2x/com.obsproject.Studio.png", "evince": "apps/96@2x/evince.png",
    "install": "apps/96@2x/system-software-install.png", "help": "apps/96@2x/system-help.png",
    "cat-office": "categories/96@2x/applications-office.png",
    "cat-games": "categories/96@2x/applications-games.png",
    "cat-multimedia": "categories/96@2x/applications-multimedia.png",
    "cat-graphics": "categories/96@2x/applications-graphics.png",
    "cat-internet": "legacy/512/applications-internet.png",
    "cat-system": "legacy/512/applications-system.png",
    "cat-accessories": "categories/96@2x/applications-accessories.png",
    "cat-education": "categories/96@2x/applications-education.png",
    "cat-desktop": "categories/96@2x/preferences-desktop.png",
    "accessibility": "apps/96@2x/preferences-desktop-accessibility.png",
}
PROPIOS = {"iaq": os.path.join(PROG, "iaq-gest.png"), "riars": os.path.join(PROG, "riars.png"),
           "artcraft": os.path.join(PROG, "artcraft.png"),
           "renou": os.path.join(G, "final", "iconos", "renou-os-256.png"),
           "asistente": os.path.join(G, "final", "iconos", "asistente-256.png"),
           "jocs": os.path.join(G, "final", "iconos", "jocs-256.png")}


def icono(nombre, s):
    ruta = PROPIOS.get(nombre) or os.path.join(MINT, RUTAS[nombre])
    return Image.open(ruta).convert("RGBA").resize((s, s), Image.LANCZOS)


def autofirma(s):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((s * .08, s * .08, s * .92, s * .92), s * .2, fill="#C8102E")
    d.text((s / 2, s / 2), "AF", font=ui(int(s * .42), 800), fill="white", anchor="mm")
    return im


def pega(base, im, x, y):
    base.alpha_composite(im, (int(x), int(y)))


def sombra(base, caja, radio=14, fuerza=26, alfa=110):
    capa = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(capa).rounded_rectangle(caja, radio, fill=(0, 0, 0, alfa))
    base.alpha_composite(capa.filter(ImageFilter.GaussianBlur(fuerza)))


def texto_sombra(base, xy, txt, f, anchor="ma"):
    capa = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(capa).text((xy[0] + 1, xy[1] + 2), txt, font=f, fill=(0, 0, 0, 220), anchor=anchor)
    base.alpha_composite(capa.filter(ImageFilter.GaussianBlur(2)))
    ImageDraw.Draw(base).text(xy, txt, font=f, fill="white", anchor=anchor)


def escritorio(directo=True, activo=None):
    """Fondo, iconos del escritorio y barra inferior al estilo de Mint."""
    base = Image.open(os.path.join(G, "final", "fondos", "principal-1920x1080.jpg")).convert("RGBA")
    iconos = [("home", "Carpeta personal"), ("iaq", "IAQ Gest"), ("artcraft", "ArtCraft"),
              ("jocs", "Jocs de Renou")]
    if directo:
        iconos.insert(0, ("install", "Instal·la Renou OS"))
    iconos.append(("trash", "Paperera"))
    for i, (n, nom) in enumerate(iconos):
        x, y = 34, 28 + i * 118
        pega(base, icono(n, 64), x + 22, y)
        texto_sombra(base, (x + 54, y + 72), nom, ui(17, 500))
    # barra inferior oscura (Mint-Y)
    barra = Image.new("RGBA", (W, PANEL), (36, 36, 36, 238))
    base.alpha_composite(barra, (0, H - PANEL))
    d = ImageDraw.Draw(base)
    y0 = H - PANEL
    d.rectangle((0, y0, 52, H), fill=(60, 60, 60, 255) if activo == "menu" else None)
    pega(base, icono("renou", 32), 10, y0 + 7)
    x = 66
    for n in ("firefox", "nemo", "iaq", "riars", "writer", "terminal"):
        pega(base, icono(n, 28), x, y0 + 9)
        x += 44
    d.line((x + 2, y0 + 10, x + 2, H - 10), fill=(90, 90, 90), width=1)
    x += 16
    if activo == "benvinguda":
        d.rectangle((x - 8, y0, x + 36, H), fill=(64, 64, 64))
        pega(base, icono("asistente", 28), x, y0 + 9)
        d.rectangle((x - 8, H - 3, x + 36, H), fill=AMARILLO)
    # bandeja: actualizaciones (escudo), red, volumen y reloj
    xr = W - 380
    escudo = [(xr, y0 + 12), (xr + 18, y0 + 8), (xr + 36, y0 + 12), (xr + 34, y0 + 26),
              (xr + 18, y0 + 38), (xr + 2, y0 + 26)]
    d.polygon([(a - 8, b) for a, b in escudo], fill="#4CAF50")
    d.line([(xr - 1, y0 + 22), (xr + 8, y0 + 30), (xr + 22, y0 + 15)], fill="white", width=4)
    cx, cy = xr + 70, y0 + 34
    for r in (6, 13, 20):
        d.arc((cx - r, cy - r, cx + r, cy + r), 225, 315, fill="white", width=3)
    sx = xr + 112
    d.polygon([(sx, y0 + 18), (sx + 7, y0 + 18), (sx + 15, y0 + 11), (sx + 15, y0 + 35),
               (sx + 7, y0 + 28), (sx, y0 + 28)], fill="white")
    for r in (8, 14):
        d.arc((sx + 12 - r, y0 + 23 - r, sx + 12 + r, y0 + 23 + r), -45, 45, fill="white", width=2)
    d.text((W - 28, y0 + 23), "dj. 31 de des.  16:45", font=ui(18, 500), fill="white", anchor="rm")
    return base


def boton(d, caja, txt, primario=False, f=None):
    f = f or ui(17, 600)
    d.rounded_rectangle(caja, 10, fill=AMARILLO if primario else "#FFFFFF",
                        outline=None if primario else "#CFCAC0", width=1)
    d.text(((caja[0] + caja[2]) / 2, (caja[1] + caja[3]) / 2), txt, font=f, fill=NEGRO, anchor="mm")


# --- Maqueta 1: escritorio con la ventana de Benvinguda -------------------------
base = escritorio(activo="benvinguda")
X, Y, VW, VH = 380, 110, 1160, 800
sombra(base, (X, Y + 10, X + VW, Y + VH + 10))
d = ImageDraw.Draw(base)
d.rounded_rectangle((X, Y, X + VW, Y + VH), 12, fill="#F7F4EC")
d.rounded_rectangle((X, Y, X + VW, Y + 50), 12, fill="#EAE5DA")
d.rectangle((X, Y + 38, X + VW, Y + 50), fill="#EAE5DA")
d.text((X + VW / 2, Y + 25), "Benvinguda a Renou OS", font=ui(18, 600), fill="#33322E", anchor="mm")
for i, c in enumerate(("#E8833A", "#C9C3B6", "#C9C3B6")):
    d.ellipse((X + VW - 30 - i * 30, Y + 17, X + VW - 14 - i * 30, Y + 33), fill=c)
# barra lateral
d.rectangle((X, Y + 50, X + 250, Y + VH - 12), fill="#EFEBE2")
d.rounded_rectangle((X, Y + VH - 24, X + 250, Y + VH), 12, fill="#EFEBE2")
secciones = [("asistente", "Benvinguda"), ("cat-desktop", "Primers passos"),
             ("iaq", "La teva associació"), ("software", "Programes opcionals"),
             ("cat-education", "Tràmits de Balears"), ("jocs", "Jocs de Renou"),
             ("renou", "Comunitat Renou"), ("help", "Ajuda")]
for i, (n, s) in enumerate(secciones):
    yy = Y + 74 + i * 56
    if i == 0:
        d.rounded_rectangle((X + 12, yy - 8, X + 238, yy + 40), 10, fill="#FFFFFF")
        d.rounded_rectangle((X + 12, yy - 8, X + 17, yy + 40), 3, fill=AMARILLO)
    pega(base, icono(n, 30), X + 30, yy + 1)
    d.text((X + 74, yy + 16), s, font=ui(17, 600 if i == 0 else 500), fill="#2B2A27", anchor="lm")
# cabecera
cx0 = X + 290
emb = Image.open(os.path.join(G, "final", "talaiot", "talaiot-256.png")).convert("RGBA").resize((150, 150))
pega(base, emb, cx0, Y + 78)
d.text((cx0 + 180, Y + 96), "Benvinguts a Renou OS", font=tit(38), fill=NEGRO)
d.text((cx0 + 182, Y + 150), "Versió 1.0 Talaiot", font=ui(22, 600), fill="#1F7F86")
d.text((cx0 + 182, Y + 188), "El sistema lliure i gratuït per a les associacions i les ràdios de Mallorca.",
       font=ui(18), fill="#3B3A36")
# tres pasos
pasos = [("1", "Tria el perfil", "Què faràs amb aquest ordinador?", ["Gestió", "Ràdio", "Totes dues"]),
         ("2", "La teva associació", "Nom, logotip i CIF per a documents i plantilles.", ["Configura"]),
         ("3", "Comptes en línia", "Google Drive, correu i Tailscale, pas a pas.", ["Connecta"])]
for i, (num, t, s, bts) in enumerate(pasos):
    bx, by, bw, bh = cx0 + i * 282, Y + 262, 262, 214
    d.rounded_rectangle((bx, by, bx + bw, by + bh), 14, fill="#FFFFFF", outline="#E2DCCF")
    d.ellipse((bx + 18, by + 18, bx + 54, by + 54), fill=AMARILLO)
    d.text((bx + 36, by + 36), num, font=tit(18), fill=NEGRO, anchor="mm")
    d.text((bx + 66, by + 36), t, font=ui(19, 700), fill=NEGRO, anchor="lm")
    palabras, linea, yy = s.split(), "", by + 72
    for p in palabras:
        if d.textlength(linea + " " + p, font=ui(16)) > bw - 40:
            d.text((bx + 20, yy), linea.strip(), font=ui(16), fill="#55524B")
            linea, yy = "", yy + 22
        linea += " " + p
    d.text((bx + 20, yy), linea.strip(), font=ui(16), fill="#55524B")
    if len(bts) == 3:
        for j, b in enumerate(bts):
            bw3 = (bw - 32 - 12) / 3
            boton(d, (bx + 16 + j * (bw3 + 6), by + 148, bx + 16 + j * (bw3 + 6) + bw3, by + 190), b,
                  primario=(j == 2), f=ui(14, 600))
    else:
        boton(d, (bx + 20, by + 148, bx + bw - 20, by + 190), bts[0], primario=True)
# programas opcionales
oy = Y + 500
d.text((cx0, oy), "Programes opcionals", font=ui(21, 700), fill=NEGRO)
d.text((cx0 + 236, oy + 4), "No venen instal·lats perquè són pesats. Instal·la'ls si els necessites.",
       font=ui(16), fill="#6A665D")
opc = [("kdenlive", "Kdenlive", "Si vols editar vídeos per a xarxes socials o per a la web, instal·la'l.", "≈ 180 MB"),
       ("obs", "OBS Studio", "Si vols emetre la ràdio en vídeo (YouTube, Twitch...) o gravar la pantalla.",
        "≈ 150 MB")]
for i, (n, nom, desc, mida) in enumerate(opc):
    ry = oy + 44 + i * 92
    d.rounded_rectangle((cx0, ry, cx0 + 826, ry + 80), 14, fill="#FFFFFF", outline="#E2DCCF")
    pega(base, icono(n, 50), cx0 + 16, ry + 15)
    d.text((cx0 + 82, ry + 16), nom, font=ui(18, 700), fill=NEGRO)
    d.text((cx0 + 82, ry + 44), desc, font=ui(15), fill="#55524B")
    d.text((cx0 + 700, ry + 40), mida, font=ui(14), fill="#8A857A", anchor="rm")
    boton(d, (cx0 + 714, ry + 20, cx0 + 810, ry + 60), "Instal·la", primario=True, f=ui(15, 700))
d.text((cx0, oy + 236), "Amb menys de 4 GB de memòria poden anar lents. Cal connexió a Internet.",
       font=ui(14), fill="#8A857A")
# pie
d.rounded_rectangle((cx0, Y + VH - 40, cx0 + 20, Y + VH - 20), 4, fill=AMARILLO)
d.line([(cx0 + 4, Y + VH - 30), (cx0 + 9, Y + VH - 25), (cx0 + 16, Y + VH - 35)], fill=NEGRO, width=3)
d.text((cx0 + 30, Y + VH - 30), "Mostra aquesta finestra en iniciar", font=ui(16), fill="#3B3A36", anchor="lm")
base.convert("RGB").save(os.path.join(SAL, "escritorio-benvinguda.png"))

# --- Maqueta 2: escritorio con el menú de inicio abierto ------------------------
base = escritorio(activo="menu")
MX, MW, MH = 4, 760, 640
MY = H - PANEL - MH - 4
sombra(base, (MX, MY, MX + MW, MY + MH), radio=10, fuerza=18, alfa=140)
menu = Image.new("RGBA", (MW, MH), (0, 0, 0, 0))
dm = ImageDraw.Draw(menu)
dm.rounded_rectangle((0, 0, MW, MH), 10, fill=(44, 44, 44, 246))
# columna de favoritos y apagado (como en Mint)
dm.rectangle((0, 0, 64, MH), fill=(36, 36, 36, 255))
dm.rounded_rectangle((0, 0, 20, MH), 10, fill=(36, 36, 36, 255))
for i, n in enumerate(("firefox", "nemo", "iaq", "riars", "writer", "terminal")):
    menu.alpha_composite(icono(n, 36), (14, 24 + i * 56))
for i, color in enumerate(("#9E9E9E", "#9E9E9E", "#E8833A")):
    cy = MH - 150 + i * 50
    dm.ellipse((18, cy, 46, cy + 28), outline=color, width=3)
    dm.line((32, cy - 2, 32, cy + 10), fill=color, width=3)
# buscador
dm.rounded_rectangle((84, 18, MW - 20, 58), 8, fill=(30, 30, 30, 255), outline=(80, 80, 80, 255))
dm.text((106, 38), "Cerca...", font=ui(18), fill=(150, 150, 150, 255), anchor="lm")
dm.text((MW - 34, 38), "kike", font=ui(16, 600), fill=(200, 200, 200, 255), anchor="rm")
# categorías
cats = [("cat-accessories", "Totes les aplicacions"), ("iaq", "Gestió de l'associació"),
        ("cat-office", "Oficina"), ("cat-education", "Tràmits de Balears"),
        ("cat-internet", "Internet i comunicació"), ("riars", "Ràdio i so"),
        ("cat-graphics", "Disseny"), ("jocs", "Jocs de Renou"),
        ("software", "Instal·la programes"), ("cat-system", "Administració")]
sel = 1
for i, (n, c) in enumerate(cats):
    yy = 78 + i * 52
    if i == sel:
        dm.rounded_rectangle((78, yy, 330, yy + 46), 8, fill=(70, 70, 70, 255))
        dm.rounded_rectangle((78, yy, 83, yy + 46), 3, fill=AMARILLO)
    menu.alpha_composite(icono(n, 30), (94, yy + 8))
    dm.text((136, yy + 23), c, font=ui(17, 600 if i == sel else 500), fill="white", anchor="lm")
dm.line((342, 78, 342, MH - 24), fill=(70, 70, 70, 255), width=1)
# aplicaciones de la categoría elegida
apps = [("iaq", "IAQ Gest", "Socis, quotes, comptabilitat i subvencions"),
        ("calc", "LibreOffice Calc", "Fulls de càlcul"),
        ("writer", "LibreOffice Writer", "Actes, cartes i plantilles"),
        (None, "AutoFirma", "Signatura electrònica de documents"),
        ("keepassxc", "KeePassXC", "Contrasenyes de l'associació"),
        ("goa", "Google Drive", "Els documents compartits de l'entitat"),
        ("syncthing", "Syncthing", "Sincronitza carpetes entre ordinadors"),
        ("dejadup", "Còpies de seguretat", "Còpies automàtiques a un disc extern")]
for i, (n, nom, desc) in enumerate(apps):
    yy = 80 + i * 66
    im = autofirma(40) if n is None else icono(n, 40)
    menu.alpha_composite(im, (362, yy + 6))
    dm.text((416, yy + 8), nom, font=ui(17, 600), fill="white")
    dm.text((416, yy + 32), desc, font=ui(14), fill=(170, 170, 170, 255))
base.alpha_composite(menu, (MX, MY))
base.convert("RGB").save(os.path.join(SAL, "escritorio-menu.png"))
print("maquetas hechas")
