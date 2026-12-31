# Renou OS 1.0 Talaiot — prompts para la parte gráfica

> **Estado (2026-12-31): las 11 imágenes generadas y elegidas** están en
> `grafica/originales/` (talaiot, fondos principal y nocturno, 8 diapositivas).
> Las diapositivas salieron en estilo **ilustración de cartel de viajes retro**
> (no "flat vector"); a partir de la 2 se pidieron así para que fueran a juego.
> El fondo minimalista, el fondo de arranque/entrada y los iconos los hago en
> vector (no se generan). Lo de abajo son los prompts originales de referencia.

Estilo común: **mar y costa de Mallorca**, con el **talaiot** como protagonista.
Los prompts están en inglés porque los generadores funcionan mejor así.

**Reglas para todas las imágenes**
- **Sin texto dentro de la imagen.** Los generadores escriben mal las letras; el
  nombre "Renou OS" y "Talaiot" los pongo yo después, con una tipografía libre.
- Genera **3–4 variantes** de cada una y quédate con la que más te guste.
- Si el generador admite "negative prompt", usa el que va debajo de cada prompt.
- Si no admite tamaños exactos, usa la proporción indicada y yo la recorto/escalo.

## Paleta propuesta

| Nombre | Color | Uso |
|---|---|---|
| Blau Mediterrani | `#0B3C5D` | color principal, barras, fondos oscuros |
| Turquesa de cala | `#1FA2A6` | acentos, botones, enlaces |
| Aigua clara | `#8FD3D1` | degradados, estados suaves |
| Marès | `#E3C99A` | piedra del talaiot, toques cálidos |
| Blanc de calç | `#F7F4EC` | fondos claros, texto sobre oscuro |
| Posta de sol | `#E8833A` | acento puntual (avisos, detalles) |

Si quieres, añade al final de cualquier prompt:
`color palette: deep Mediterranean blue #0B3C5D, turquoise #1FA2A6, light aqua #8FD3D1, warm sandstone #E3C99A, lime white #F7F4EC, small sunset orange accent #E8833A`

---

## 1. Ilustración del talaiot (imagen de la versión 1.0, NO es el logo)
El logo de la distro es el bocadillo de Renou ("Renou OS"), ya hecho en
`grafica/marca/`. El talaiot es la **imagen de la versión Talaiot**: pantalla de
arranque, portada del instalador y fondos. No hace falta que funcione en pequeño.
Proporción **1:1**, mínimo 2048×2048, idealmente con fondo transparente.

**Prompt recomendado (corregido tras la prueba 01: que no parezca un iglú)**
```
Circular emblem illustration, flat vector style: inside a thick deep-blue circle, an authentic Balearic talaiot — a prehistoric truncated-cone tower with a FLAT TOP, built from LARGE, IRREGULAR, rough-cut cyclopean stone blocks of different sizes laid without mortar, NOT regular bricks, NOT an igloo, NOT a dome. Three concentric radio waves rising from the flat top. Calm turquoise sea with simple wavy lines at its base, and a low half sun behind in sunset orange #E8833A. Limited palette: deep Mediterranean blue #0B3C5D, turquoise #1FA2A6, sandstone #E3C99A, orange #E8833A. Bold, simple shapes, plain white background. No text.
```
Negative: `igloo, dome, beehive, regular bricks, rounded top, door, wifi symbol, yellow, text, gradients, 3D, photorealistic`

Los prompts A, B y C de abajo son los originales, por si quieres otras variantes.

**Idea**: un talaiot estilizado (torre troncocónica de piedras grandes) del que
salen ondas, como una antena de radio: la torre prehistórica que comunica.
Debajo, una línea de mar.

**Prompt A (plano, recomendado)**
```
Minimalist flat vector logo symbol: a stylized Balearic talaiot (prehistoric truncated-cone tower made of large stacked stones) seen from the side, with three concentric radio waves rising from its top like a broadcasting antenna, and a simple wavy sea line at its base. Geometric, bold, clean shapes, only 2-3 flat colors: deep Mediterranean blue #0B3C5D and turquoise #1FA2A6, with warm sandstone #E3C99A for the stones. Centered on a plain white background, lots of empty space around it, works at small sizes as an app icon. No text, no letters.
```
Negative: `text, letters, words, watermark, gradients, 3D, photorealistic, shadows, clutter, thin lines, many details`

**Prompt B (insignia redonda)**
```
Circular emblem logo, flat vector style: inside a circle, a stylized prehistoric Mallorcan talaiot stone tower on a small hill by the sea, radio waves rising from the top of the tower, calm sea waves in the foreground and a low sun behind. Simple geometric shapes, limited palette of deep blue #0B3C5D, turquoise #1FA2A6 and sandstone #E3C99A. Plain white background. No text.
```

**Prompt C (monolínea)**
```
Monoline logo icon, single continuous stroke of uniform thickness: a talaiot (Balearic prehistoric stone tower, truncated cone with visible stone blocks) whose top turns into curved radio signal waves, with a single wave line for the sea underneath. Deep Mediterranean blue #0B3C5D line on plain white background, modern, minimal, iconic. No text.
```

---

## 2. Fondo de escritorio principal
Proporción **16:9**, ideal **3840×2160** (o 2560×1440).

```
Wide panoramic wallpaper of a calm Mallorcan cove at golden hour: turquoise crystal-clear water, pale limestone cliffs with pine trees, and on a rocky hill in the distance the silhouette of an ancient talaiot (prehistoric Balearic stone tower). Soft, slightly stylized digital painting with smooth gradients, serene and uncluttered. The left half and centre are quiet open sky and sea, so desktop icons stay readable. Palette of deep Mediterranean blue, turquoise and warm sandstone. No people, no boats, no text.
```
Negative: `text, watermark, people, boats, buildings, hotels, busy details, oversaturated, HDR`

## 3. Fondo alternativo minimalista (para PCs viejos y pantallas pequeñas)
Proporción **16:9**, 1920×1080 basta.

```
Minimalist abstract wallpaper: layered flat wave shapes in gradients from deep Mediterranean blue #0B3C5D to turquoise #1FA2A6 and light aqua #8FD3D1, with a small, subtle flat silhouette of a talaiot stone tower on the horizon line in the lower right. Clean, calm, vector style, plenty of empty space. No text.
```

## 4. Fondo nocturno (modo oscuro)
Proporción **16:9**, 3840×2160.

```
Night seascape wallpaper of the Mallorcan coast: dark deep-blue sea under a starry sky, the silhouette of a prehistoric talaiot stone tower on a coastal hill, faint concentric radio waves glowing softly in turquoise from its top into the night sky. Calm, elegant, minimal, smooth gradients, mostly dark so it is comfortable for the eyes. No text, no people.
```

---

## 5. Pantalla de arranque (GRUB) y pantalla de entrada (LightDM)
Proporción **16:9**, 1920×1080. Fondo muy sencillo: encima van el menú o la caja
de usuario y el logo, que pongo yo.

```
Very simple, soft background for a computer boot screen: smooth vertical gradient from deep Mediterranean blue #0B3C5D at the top to turquoise #1FA2A6 at the bottom, with a few gentle flat wave lines near the bottom edge and a tiny faint talaiot silhouette on the horizon. Large empty calm area in the centre. Flat vector style, no text, no logos.
```

## 6. Animación de arranque (Plymouth)
No hace falta generar nada: uso la **ilustración del talaiot** sobre fondo azul
liso, con el logo de Renou OS debajo, y le añado las ondas animadas.

---

## 7. Diapositivas del instalador (Calamares)
Proporción **16:9**, 1600×900. Ilustraciones sin texto; los títulos los pongo yo
en catalán. Mismo estilo para todas:

**Estilo común** (añadir al final de cada una):
`flat vector illustration, friendly and warm, Mediterranean palette of deep blue #0B3C5D, turquoise #1FA2A6, sandstone #E3C99A and white, clean background, no text, no logos`

1. **Benvinguda** — `A talaiot stone tower on a hill by a turquoise sea, with radio waves rising from it, a small Mallorcan village and almond trees around.`
2. **Gestió de l'associació** — `A group of diverse people around a table in a sunny Mallorcan stone house, with a laptop, documents and a calendar, organising a community association.`
3. **La ràdio** — `A small community radio studio with a microphone, headphones, a mixing desk and a laptop, a window showing the Mallorcan sea; sound waves floating in the air.`
4. **Oficina i tràmits** — `A laptop showing documents and a digital signature, a printer, folders and a stamp, on a desk with a view of olive trees.`
5. **Disseny i xarxes** — `A creative desk with a laptop showing a festival poster, a camera, colour swatches and social media icons as abstract bubbles.`
6. **Jocs amb sabor mallorquí** — `A playful scene with a game controller, a ensaïmada pastry, a xeremia (Mallorcan bagpipe), a dimoni mask from Mallorcan festivals and colourful game pieces, joyful and fun.`
7. **Còpies i núvol** — `Documents flying safely from a laptop to a cloud and to an external hard drive, with a small shield; Mallorcan sky and sea in the background.`
8. **Comunitat Renou** — `A map-like illustration of Mallorca with small connected dots and lines between towns, little talaiot and radio-wave icons, representing a network of associations.`

---

## 8. Icono del asistente de primer arranque y de "Jocs de Renou"
Proporción **1:1**, 1024×1024.

- **Asistente** — `Flat app icon, rounded square, a small talaiot tower with a friendly sparkle and a checklist, deep blue and turquoise, no text.`
- **Jocs de Renou** — `Flat app icon, rounded square, a game controller combined with an ensaïmada spiral shape, turquoise and sandstone colours, playful, no text.`

---

## Qué tienes que devolverme
- Ilustración del talaiot elegida (si puedes, también con fondo transparente).
- Fondo principal, minimalista y nocturno.
- Fondo de arranque/entrada.
- Las 8 diapositivas.
- Los 2 iconos.

Déjalos en `~/distro/grafica/originales/` (o mándamelos como prefieras) y yo hago
los recortes, el SVG del logo, los textos y la integración en la distro.
