"""Gráficos vectoriales de Renou OS 1.0 Talaiot (no generados con IA).

Crea en <salida>:
  fondo-minimalista.svg  fondo de escritorio ligero (olas + talaiot en el horizonte)
  fondo-arranque.svg     fondo de GRUB y de la pantalla de entrada (más calmado)
  icono-asistente.svg    asistente de primer arranque (bocadillo de Renou con ✓)
  icono-jocs.svg         Jocs de Renou (mando con espiral de ensaïmada)
Uso: python vectores.py <salida>
"""
import math
import os
import sys

AZUL, TURQUESA, AGUA, MARES, BLANCO, NARANJA = (
    "#0B3C5D", "#1FA2A6", "#8FD3D1", "#E3C99A", "#F7F4EC", "#E8833A")
AMARILLO, NEGRO = "#FFD23F", "#161616"
salida = sys.argv[1]
os.makedirs(salida, exist_ok=True)


def guardar(nombre, w, h, cuerpo):
    with open(os.path.join(salida, nombre), "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
                f'width="{w}" height="{h}">\n{cuerpo}\n</svg>\n')


def ola(w, y, amp, largo, fase=0.0, abajo=None):
    """Trazado cerrado de una ola suave que cruza todo el ancho a la altura y."""
    abajo = abajo if abajo is not None else y + 2000
    pts = []
    n = 160
    for i in range(n + 1):
        x = w * i / n
        yy = y + amp * math.sin(2 * math.pi * x / largo + fase) \
            + amp * 0.35 * math.sin(2 * math.pi * x / (largo * 0.47) + fase * 1.7)
        pts.append(f"{x:.1f},{yy:.1f}")
    return f"M0,{abajo} L" + " L".join(pts) + f" L{w},{abajo} Z"


def talaiot(cx, base, alto, color, piedras=None, opacidad=1.0):
    """Silueta de talaiot: tronco de cono con la parte de arriba plana."""
    abajo = alto * 1.75   # los talaiots son más anchos que altos
    arriba = alto * 1.15
    p = (f'<path d="M{cx-abajo/2:.1f},{base:.1f} L{cx-arriba/2:.1f},{base-alto:.1f} '
         f'L{cx+arriba/2:.1f},{base-alto:.1f} L{cx+abajo/2:.1f},{base:.1f} Z" '
         f'fill="{color}" opacity="{opacidad}"/>')
    if piedras:
        # hiladas de piedras irregulares: líneas horizontales y juntas desplazadas
        filas = 5
        for i in range(1, filas):
            y = base - alto * i / filas
            mitad = (abajo + (arriba - abajo) * i / filas) / 2
            p += (f'<line x1="{cx-mitad:.1f}" y1="{y:.1f}" x2="{cx+mitad:.1f}" y2="{y:.1f}" '
                  f'stroke="{piedras}" stroke-width="{alto*0.018:.1f}" opacity="{opacidad}"/>')
        for i in range(filas):
            y0, y1 = base - alto * i / filas, base - alto * (i + 1) / filas
            mitad = (abajo + (arriba - abajo) * (i + .5) / filas) / 2
            desfase = (0.18, -0.12, 0.3, -0.25, 0.05)[i]
            for f in (-0.45, 0.1, 0.62):
                x = cx + mitad * (f + desfase) * 0.9
                if abs(x - cx) < mitad * 0.92:
                    p += (f'<line x1="{x:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y1:.1f}" '
                          f'stroke="{piedras}" stroke-width="{alto*0.018:.1f}" opacity="{opacidad}"/>')
    return p


def ondas(cx, y, r0, paso, n, color, grosor, opacidad):
    out = ""
    for i in range(n):
        r = r0 + paso * i
        a = math.radians(38)
        x1, y1 = cx - r * math.sin(a), y - r * math.cos(a)
        x2, y2 = cx + r * math.sin(a), y - r * math.cos(a)
        out += (f'<path d="M{x1:.1f},{y1:.1f} A{r:.1f},{r:.1f} 0 0 1 {x2:.1f},{y2:.1f}" '
                f'fill="none" stroke="{color}" stroke-width="{grosor}" stroke-linecap="round" '
                f'opacity="{opacidad * (1 - i * 0.22):.2f}"/>')
    return out


# --- Fondo minimalista (1920x1080) -----------------------------------------
W, H = 1920, 1080
horizonte = 700
c = f'''<defs>
<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{AZUL}"/><stop offset="0.62" stop-color="#155E7A"/>
<stop offset="1" stop-color="{TURQUESA}"/></linearGradient>
<linearGradient id="mar" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{TURQUESA}"/><stop offset="1" stop-color="{AZUL}"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#cielo)"/>
<circle cx="1500" cy="{horizonte}" r="125" fill="{NARANJA}" opacity="0.9"/>
<path d="M1290,{horizonte} Q1430,{horizonte-62} 1560,{horizonte-58} Q1700,{horizonte-50} 1830,{horizonte} Z" fill="#0E4A63"/>
{talaiot(1500, horizonte - 52, 70, "#0E4A63", piedras="#0B3C5D")}
{ondas(1500, horizonte - 140, 34, 26, 3, AGUA, 5, 0.6)}
<rect y="{horizonte}" width="{W}" height="{H-horizonte}" fill="url(#mar)"/>
<path d="{ola(W, horizonte + 70, 10, 520, 0.4)}" fill="{AGUA}" opacity="0.18"/>
<path d="{ola(W, horizonte + 150, 16, 640, 1.9)}" fill="{TURQUESA}" opacity="0.45"/>
<path d="{ola(W, horizonte + 250, 20, 760, 3.1)}" fill="#13708A" opacity="0.8"/>
<path d="{ola(W, horizonte + 330, 18, 900, 0.9)}" fill="{AZUL}"/>'''
guardar("fondo-minimalista.svg", W, H, c)

# --- Fondo de arranque / entrada (1920x1080) -------------------------------
c = f'''<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{AZUL}"/><stop offset="1" stop-color="#12627C"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#g)"/>
<path d="{ola(W, 900, 10, 700, 0.3)}" fill="{TURQUESA}" opacity="0.16"/>
<path d="{ola(W, 950, 14, 820, 2.2)}" fill="{TURQUESA}" opacity="0.22"/>
<path d="{ola(W, 1005, 12, 980, 4.0)}" fill="{AZUL}" opacity="0.55"/>
{talaiot(1690, 902, 26, AZUL, opacidad=0.55)}'''
guardar("fondo-arranque.svg", W, H, c)

# --- Icono del asistente: bocadillo de Renou con ✓ --------------------------
S = 256
c = f'''<rect x="20" y="22" width="216" height="176" rx="54" fill="{AMARILLO}"/>
<polygon points="66,196 118,196 72,238" fill="{AMARILLO}"/>
<path d="M78,112 L114,148 L180,78" fill="none" stroke="{NEGRO}" stroke-width="28"
 stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="200" cy="44" r="10" fill="{BLANCO}"/>
<path d="M200,20 v12 M200,56 v12 M176,44 h12 M212,44 h12" stroke="{BLANCO}" stroke-width="6" stroke-linecap="round"/>'''
guardar("icono-asistente.svg", S, S, c)

# --- Icono de Jocs de Renou: mando con espiral de ensaïmada -----------------
espiral = []
for i in range(0, 361 * 2, 6):
    t = math.radians(i)
    r = 3 + 21 * i / 720
    espiral.append(f"{86 + r*math.cos(t):.1f},{128 + r*math.sin(t):.1f}")
c = f'''<rect x="8" y="8" width="240" height="240" rx="56" fill="{TURQUESA}"/>
<path d="M60,84 h136 c30,0 44,30 48,70 c4,40 -6,62 -26,62 c-18,0 -26,-22 -44,-34 h-92
 c-18,12 -26,34 -44,34 c-20,0 -30,-22 -26,-62 c4,-40 18,-70 48,-70 Z" fill="{BLANCO}"/>
<polyline points="{' '.join(espiral)}" fill="none" stroke="{MARES}" stroke-width="7" stroke-linecap="round"/>
<polyline points="{' '.join(espiral)}" fill="none" stroke="#C9A56B" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="166" cy="114" r="11" fill="{AMARILLO}"/>
<circle cx="190" cy="138" r="11" fill="{NARANJA}"/>
<circle cx="142" cy="138" r="11" fill="{AZUL}"/>
<circle cx="166" cy="162" r="11" fill="{TURQUESA}"/>'''
guardar("icono-jocs.svg", S, S, c)
print("vectores hechos")
