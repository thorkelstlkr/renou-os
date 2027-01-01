# Renou OS — documento de diseño

Decisiones tomadas con Kike el 2026-12-31. Nada construido todavía.

## Objetivo
Distribución ligera para la gestión cotidiana de asociaciones sin ánimo de lucro
y de emisoras de radio online de asociaciones. Forma parte del **ecosistema Renou**
(RIARS, RiarsCast, IAQ-Gest, agenda, empleo, jocs...): sin grandes pretensiones,
una alternativa real, gratuita y accesible, **personalizada para Mallorca**.
Pensada para repartir a cualquier asociación.

## Base y equipos
- Debian 13 (trixie), construida con `live-build`.
- Solo PC de 64 bits (amd64): PCs viejos o donados (2–4 GB de RAM) y PCs normales.
  Sin ARM ni 32 bits (RIARS e IAQ-Gest solo se publican para amd64).
- ISO híbrida: **USB en vivo + instalador** (Calamares). Arranque BIOS y UEFI.
- Escritorio (decidido el 2026-12-31, sustituye a lo anterior): de Linux Mint se
  conserva sobre todo **la capacidad de funcionar en ordenadores ligeros**, con su
  aspecto familiar para quien viene de Windows.
  - **XFCE por defecto**, con aspecto de Mint (como la edición XFCE de Mint):
    tema Mint-Y, barra abajo, menú Whisker, iconos en el escritorio.
  - **Cinnamon opcional**, instalable desde la bienvenida para equipos potentes.
  - Tema e iconos **Mint-Y**: mint-y-icons está en Debian; mint-themes se toma
    de los repositorios de **LMDE 7** (base: Debian 13 + piezas de LMDE, decidido).
- **Ligereza** (decidido el 2026-12-31):
  - **Un solo navegador de serie** (Firefox ESR); Chromium como opcional.
  - **Tienda ligera** (la de LliureX o mintinstall), no GNOME Software.
  - **Servicios apagados hasta que el asistente active su perfil**: Syncthing,
    filtro web, Veyon/Epoptes, servidor de RIARS, etc.
  - **Modo ligero automático** con poca RAM: sin efectos visuales, memoria
    comprimida (zram) y menos programas al arrancar.

## Idiomas
- Menú de idioma en el arranque; **catalán por defecto**.
- Incluidos de serie (interfaz, diccionarios y corrector): **català, castellano e
  inglés** (gallego y euskera descartados el 2026-12-31 al enfocarla en Mallorca).
- **Corrector català balear**: LanguageTool con la variante balear por defecto en
  LibreOffice y Thunderbird.

## Una sola edición con asistente de primer arranque
El asistente:
1. **Elige perfil**: Gestión, Radio y/o **Educació** (combinables). Muestra/oculta programas en el menú
   y, si el equipo es la emisora, activa el servidor de RIARS.
2. **Datos de la asociación**: nombre, logo y CIF para plantillas y configuración inicial.
3. **Cuentas en línea**: Google Drive, correo y Tailscale paso a paso.
4. **Guía de bienvenida**: qué programa sirve para cada cosa y enlaces a la ayuda.

### Pantalla «Benvinguda a Renou OS» (decidido por Kike el 2027-01-01)
- **Asistente paso a paso** (`/usr/bin/renou-benvinguda`, Python + GTK3, ca/es/en):
  Inici → Perfils → Programes opcionals → Còpies i núvol → Aplicar → Ajuda i comunitat.
- **Cuándo sale**: tras instalar, en cada inicio de sesión **hasta desmarcar** «Mostra aquesta
  finestra en iniciar». No sale en el USB en vivo. Siempre está en el menú (Configuració).
- **Un perfil cambia**: iconos del escritorio y del panel, favoritos del menú, instala lo que
  falte (Educació) y activa sus servicios. Desactivar un perfil quita iconos, no borra programas.
- **Instalar** pasa por `pkexec /usr/lib/renou/renou-benvinguda-admin instal-la <paquetes>`
  (solo instala de los repositorios; valida los nombres). Estado en `~/.config/renou/benvinguda.json`.
- Pendiente: «Datos de la asociación», «Cuentas en línea» con Tailscale y la opción de
  emisora (servidor RIARS) cuando RIARS tenga servidor.

## Perfil "Educació" (decidido el 2026-12-31)
No es una ISO aparte: es un **perfil más del asistente** (Gestió, Ràdio, **Educació**,
combinables) en la misma ISO. Se diseña y construye **a la vez** que la 1.0.
Público: **secundaria y bachillerato, profesorado y ordenadores de centros y aulas**
(no primaria).

Extras elegidos:
- **Control parental y filtro**: tiempo de uso (Timekpr-nExT) y filtro de webs
  mediante un DNS familiar configurable desde el asistente.
- **Radio escolar con RIARS**: perfil de radio para centros, con programación
  sencilla y plantillas de programas hechos por alumnos.
- **Recursos de Baleares**: accesos a GestIB, a las plataformas educativas de la
  Conselleria (por confirmar cuáles) y a recursos en catalán.
- **Funcionar sin Internet**: Kiwix con la Wikipedia en catalán y otros recursos
  sin conexión. Los contenidos se descargan desde el asistente (son varios GB:
  no van en la ISO).

Programas propuestos (por confirmar con Kike):
- **Estudiantes**: GeoGebra (repositorio oficial, no está en Debian), Thonny
  (Python), Arduino IDE 2 (AppImage oficial; el de Debian es antiguo), Stellarium,
  Avogadro, Anki, Zotero (oficial), LibreOffice, GIMP, Inkscape, Audacity.
- **Profesorado**: OpenBoard (pizarra digital), Xournal++ (corregir PDF a mano),
  LibreOffice Impress.
- **Aulas**: Veyon o Epoptes (ver y controlar las pantallas del aula desde el
  equipo del profesor) y **equipos que se restauran solos al reiniciar** para
  ordenadores compartidos (método por decidir).

Piezas de **LliureX**: se toma todo lo que tiene licencia libre declarada y se
adapta lo necesario (Kike, 2026-12-31). Inventario y reglas en `educacio/LLIUREX.md`.
Lo que no tiene licencia (modo examen, filtro Guard, restauración de aulas...)
queda pendiente de pedir permiso al equipo de LliureX.

## Programas propios (de serie)
- **IAQ-Gest** (github.com/thorkelstlkr/iaq-gest, .deb amd64). **Acceso directo en
  el escritorio desde el primer momento.**
- **RIARS** (github.com/thorkelstlkr/RIARS-…, .deb amd64): app de escritorio
  siempre; servidor `riars-server` incluido pero **desactivado** hasta que el
  asistente (perfil Radio/emisora) lo active.
- **ArtCraft Launcher** (instalador de la Craft App Suite, alternativas libres a
  Adobe/MS Office, hay .deb): **en el escritorio y en el menú de inicio**.
  Repositorio oficial: **github.com/storytold/craft-launcher** (Apache-2.0, de
  Learning Machines LLC). Última estable comprobada: v0.21.3 (2026-12-25), .deb
  x86_64 de 27 MB, sha256 verificado; depende solo de bibliotecas básicas de X11/Wayland.
  Usar solo versiones estables (sin "-exp"). Su propio programa ya se encarga de
  instalar y actualizar las apps de la suite.

## Resto de programas
- **Oficina y trámites**: LibreOffice completo (con plantillas de actas, cartas y
  presupuestos), **AutoFirma + configurador FNMT** (añadidos aparte, no están en
  Debian), PDF Arranger, Xournal++, impresoras y escáner.
- **Comunicación**: Thunderbird, Jitsi Meet (como app), Telegram Desktop,
  acceso directo a **WhatsApp Web** en ventana propia.
- **Navegadores**: Firefox ESR de serie; Chromium opcional desde la bienvenida.
- **Diseño**: GIMP, Inkscape, Scribus.
- **Radio y audio**: Audacity, Kid3, conversor de formatos, audio de
  baja latencia (PipeWire), qpwgraph, EasyEffects. **Sin Mixxx ni butt** (ya lo cubre RIARS).
- **Nube y copias**: Déjà Dup (disco externo), Timeshift (instantáneas),
  Syncthing, **Google Drive en el explorador de archivos** (cuentas en línea/gvfs).
- **Asistencia remota**: RustDesk y Tailscale (repositorios propios de cada uno).
- **Accesibilidad básica**: Orca, lupa y alto contraste desde el arranque.
- **Voz sintética en catalán**: voces **Matxa del Projecte Aina**, con la
  **variante balear por defecto** (decidido el 2026-12-31: uso no comercial,
  con su licencia y aviso; no quedan bajo la MIT de Renou OS).

## Programas opcionales (no vienen de serie)
Decidido el 2026-12-31: **Kdenlive y OBS Studio no se instalan de serie** (pesados
para PCs de 2 GB y engordan la ISO). En la **pantalla de inicio / bienvenida**
aparecen con un botón de **instalación rápida y clara** y una recomendación de
instalarlos si se van a usar sus funciones:
- **Kdenlive** — "Si vols editar vídeos per a xarxes socials o per a la web, instal·la'l."
- **OBS Studio** — "Si vols emetre el programa de ràdio en vídeo (YouTube, Twitch...)
  o gravar la pantalla, instal·la'l." El asistente lo recomienda también al elegir el perfil Radio.
- La instalación necesita internet; avisar si no hay conexión. Indicar cuánto
  ocupan y que con menos de 4 GB de RAM pueden ir lentos.

## Toques mallorquines
- **Trámites de Baleares**: accesos a la sede electrónica del Govern, ATIB,
  registro de asociaciones de las Illes Balears, Consell de Mallorca y ayuntamientos.
- **Plantillas de asociaciones** adaptadas a Baleares: estatutos, actas,
  certificados y solicitudes de subvención.
- **Ecosistema Renou** enlazado desde la guía de bienvenida: agenda de renou.org,
  bolsa de empleo de Baleares, RiarsCast, etc.
- **Ocio / Juegos**: acceso a los juegos de www.renou.org/jocs en la sección de
  juegos del menú. **El instalador (Calamares, diapositivas) menciona que incluye
  juegos con sabor mallorquín.**

## Actualizaciones
- Sistema: **actualizaciones de seguridad automáticas** (unattended-upgrades).
- RIARS, IAQ-Gest y ArtCraft: **aviso de nueva versión** — un pequeño programa
  consulta las releases de GitHub, avisa y descarga/instala el .deb nuevo.

## Imagen
- Nombre: **Renou OS**, con un **nombre mallorquín por versión**. Antes era "Renou Linux".
- **Versión 1.0: "Talaiot"** (Renou OS 1.0 Talaiot). Kike: recoge lo de la talaia y le
  añade el punto prehistórico, como origen de toda la cultura balear.
  Candidatos para siguientes versiones: Talaia, Xeremia, Trempó, Bauxa, Rondalla,
  Tramuntana, Pa amb oli.
- **Marca fija (igual en todas las versiones)**: el logo de la Associació Renou
  (bocadillo amarillo `#FFD23F`, texto negro `#161616`, tipografía libre Unbounded 900)
  con el texto **"Renou OS"** dentro del bocadillo (R mayúscula), sin fondo.
  Icono pequeño: bocadillo con **"R"**. Archivos en `grafica/marca/` (SVG generados
  con `grafica/herramientas/logo.py`). Los acentos fijos de la interfaz (botones,
  menús) van en amarillo/negro de Renou.
- **Imagen de cada versión**: la 1.0 Talaiot usa una **ilustración del talaiot**
  (piedras grandes e irregulares, parte de arriba plana; que no parezca un iglú)
  en estilo **mar y costa** (azules del Mediterráneo, calas y talaias) para la
  pantalla de arranque (splash), el fondo de escritorio y la portada del instalador.
  Cada versión cambia ilustración y paleta; la marca no.
- **Parte gráfica**: Kike quiere que le dé los **prompts preparados** para generar
  las imágenes (logo, fondos, arranque, instalador...), no generarlas yo.
- Imagen propia completa: logo, fondos, pantalla de arranque (GRUB/Plymouth),
  pantalla de entrada (LightDM) e instalador (Calamares) con nombre y colores propios.

## Construcción y reparto
- Repositorio propio en GitHub; la ISO se construye con **GitHub Actions** y se
  publica en **Releases**. El servidor de casa solo para pruebas.

## Base: Debian 13 + piezas de LMDE 7 (decidido el 2026-12-31)
Linux Mint Debian Edition 7 "Gigi" (octubre de 2025) está basada en Debian 13 y
trae Cinnamon con todas las herramientas de Mint (mintupdate, mintinstall,
mintwelcome, mint-themes, instalador), con licencia GPL. Opciones:
(a) seguir con Debian 13 y tomar de LMDE solo esos paquetes; (b) partir de LMDE 7.
**Decidido: (a)**. Ver `educacio/ALTERNATIVAS.md`.

## Pendiente de decidir / comprobar
- Ilustración definitiva del talaiot (versión 1.0).
- Cómo encaja la persistencia en USB (no elegida: solo vivo + instalable).
- Gestor de actualizaciones y tienda concretos (probar en la primera ISO de prueba).
- Tamaño final de la ISO: se construye **con los paquetes recomendados** (como Debian y Mint),
  porque sin ellos faltaban piezas básicas (wifi, suspender, aceleración gráfica, impresoras).
  Decidido (Kike, 1-1-2027): el tamaño puede llegar a unos 4 GB; la ligereza se consigue con
  servicios apagados y el modo ligero, no recortando la ISO. Beta 1 sin recomendados: 2,3 GB.
