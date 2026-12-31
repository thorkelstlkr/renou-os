#!/usr/bin/env python3
"""Copia y adapta los gráficos de grafica/ al árbol del sistema (config/ de live-build).
Uso: grafics.py <carpeta grafica> <carpeta config>   (necesita python3-pil)"""
import sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw

G, C = Path(sys.argv[1]), Path(sys.argv[2])
F = G / "final"
R = C / "includes.chroot"

def dest(p):
    p = R / p
    p.parent.mkdir(parents=True, exist_ok=True)
    return p

def ajusta(origen, destino, ancho):
    im = Image.open(origen).convert("RGBA")
    alto = round(im.height * ancho / im.width)
    im.resize((ancho, alto), Image.LANCZOS).save(destino)

talaiot = F / "talaiot" / "talaiot-1024.png"
logo = G / "marca" / "png" / "logo-renou-os-1200.png"
icono = F / "iconos" / "renou-os-512.png"

# Fondos de escritorio
for f in sorted((F / "fondos").glob("*.jpg")):
    shutil.copy(f, dest(f"usr/share/backgrounds/renou/{f.name}"))

# Iconos (tema hicolor)
for f in sorted((F / "iconos").glob("*.png")):
    nombre, tam = f.stem.rsplit("-", 1)
    app = {"renou-os": "renou-os", "jocs": "renou-jocs", "asistente": "renou-asistente"}[nombre]
    shutil.copy(f, dest(f"usr/share/icons/hicolor/{tam}x{tam}/apps/{app}.png"))

# Marca general
ajusta(talaiot, dest("usr/share/renou/talaiot.png"), 512)
ajusta(logo, dest("usr/share/renou/logo-entrada.png"), 320)
shutil.copy(F / "arranque" / "fondo-arranque-1920x1080.png", dest("usr/share/renou/grub-fons.png"))

# Plymouth
ajusta(talaiot, dest("usr/share/plymouth/themes/renou/talaiot.png"), 280)
ajusta(logo, dest("usr/share/plymouth/themes/renou/logo.png"), 260)
s = 4; d = 14
p = Image.new("RGBA", (d * s, d * s), (0, 0, 0, 0))
ImageDraw.Draw(p).ellipse([0, 0, d * s - 1, d * s - 1], fill=(0xFF, 0xD2, 0x3F, 255))
p.resize((d, d), Image.LANCZOS).save(dest("usr/share/plymouth/themes/renou/punto.png"))

# Instalador Calamares
b = "etc/calamares/branding/renou"
ajusta(logo, dest(f"{b}/logo.png"), 256)
ajusta(icono, dest(f"{b}/icona.png"), 128)
ajusta(talaiot, dest(f"{b}/benvinguda.png"), 420)
for f in sorted((F / "diapositivas").glob("*.jpg")):
    shutil.copy(f, dest(f"{b}/diapositives/{f.name}"))

# Tipografías de la marca
for f in ("Unbounded.ttf", "DMSans.ttf", "OFL-Unbounded.txt", "OFL-DMSans.txt"):
    shutil.copy(G / "marca" / "fuentes" / f, dest(f"usr/share/fonts/truetype/renou/{f}"))

# GRUB del USB en vivo: fondo y emblema
gp = C / "bootloaders" / "grub-pc"
Image.open(F / "arranque" / "fondo-arranque-1920x1080.png").convert("RGB").save(gp / "splash.png")
ajusta(talaiot, gp / "live-theme" / "talaiot.png", 160)
print("gráficos listos")
