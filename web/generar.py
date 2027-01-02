#!/usr/bin/env python3
"""Genera la web de Renou OS en català (index.html) i castellà (es/index.html)
a partir d'una sola plantilla. Ús: python3 web/generar.py

Quan hi hagi una descàrrega pública, posa l'enllaç a DESCARREGA (i la mida a MIDA)."""
from pathlib import Path

BASE = "https://thorkelstlkr.github.io/renou-os/"
GITHUB = "https://github.com/thorkelstlkr/renou-os"
DESCARREGA = "https://drive.google.com/file/d/1DGKQ6QiLAIc6Y72-UBvavvh0JMEmvBNS/view"  # enllaç públic a la ISO (buit = encara no n'hi ha)
MIDA = "2,7 GB"
VERSIO = "1.0 Talaiot beta 4"
SHA256 = "264c7bac92371932664c0c95abb7646deb55889c33f8ac6d56da351619f1bf74"

T = {
 "ca": {
  "lang": "ca", "locale": "ca_ES", "arrel": "", "altre": "es/",
  "title": "Renou OS · El sistema operatiu per a tothom",
  "desc": "Renou OS és el sistema operatiu lliure i gratuït per a tothom: lleuger, en català i fàcil per a qui ve de Windows. Basat en Debian, amb eines pensades per a associacions, ràdios comunitàries i centres educatius.",
  "salta": "Salta al contingut", "menu": "☰ Menú",
  "n_que": "Què és", "n_prog": "Programes", "n_capt": "Captures", "n_prova": "Prova-la", "n_preg": "Preguntes",
  "etiqueta": "Nova · 1.0 «Talaiot» en proves",
  "h1": "El sistema operatiu per a tothom",
  "heroi": "Renou OS és el sistema operatiu lliure i gratuït per a <strong>tothom</strong>: per a casa, l'escola, la feina o l'entitat. Converteix qualsevol ordinador, també els antics o donats, en un equip a punt per treballar, estudiar i crear. I a més porta <strong>eines pensades per a les associacions</strong>: gestió de socis i comptes, ràdio comunitària i molt més. És molt lleuger i funciona amb molt pocs recursos.",
  "punts": ["Per a tothom: casa, escola, feina i entitats", "Dona una segona vida a ordinadors antics o donats", "Tot el que cal, ja instal·lat i en català", "Fàcil per a qui ve de Windows"],
  "b_desc": "Descarrega Renou OS", "b_aviat": "Descàrrega, molt aviat", "b_github": "Mira-la a GitHub",
  "nota_desc": f"Versió {VERSIO} · ISO de {MIDA} · 64 bits. És una versió de proves. "
               f"Google Drive avisa que no pot analitzar fitxers tan grans: pitjau el botó per baixar-la igualment. "
               f"<br><small>SHA-256: <code style=\"word-break:break-all\">{SHA256}</code></small>",
  "nota_aviat": "Ara mateix s'està provant en ordinadors reals. Molt aviat es podrà descarregar aquí.",
  "alt_escriptori": "Escriptori de Renou OS amb el fons del talaiot i la cala, i les icones de Jocs de Renou, ArtCraft i IAQ Gest",
  "qui_h": "Pensat per a qui fa feina de barri",
  "qui_p": "Renou OS neix a l'Associació Renou, al nord de Mallorca, per donar a les entitats petites el mateix que tenen les grans: un sistema que ho té tot, sense llicències ni quotes i fins i tot en els ordinadors que altres descarten.",
  "q1_h": "Associacions", "q1_p": "Socis, quotes, comptabilitat, actes i subvencions amb IAQ-Gest, i tota l'oficina per als tràmits de cada dia.",
  "q2_h": "Ràdios comunitàries", "q2_p": "RIARS de sèrie: programació, falques i emissió en directe per Internet, amb les eines d'àudio que calen.",
  "q3_h": "Centres educatius", "q3_p": "El perfil Educació (en preparació) afegirà eines per a l'aula, la ràdio escolar i recursos en català.",
  "prog_h": "Els programes de sèrie",
  "prog_p": "Obres l'ordinador i ja hi són, a l'escriptori i al menú.",
  "riars_p": "Automatització de ràdio: música, falques, programes i emissió en directe.",
  "iaq_p": "Gestió integral de l'associació, amb el teu assistent d'IA si vols.",
  "art_p": "Suite creativa lliure amb les mateixes interfícies que els programes de Windows.",
  "jocs_p": "Jocs amb sabor mallorquí, a un clic des de l'escriptori.",
  "mes_info": "Més informació →", "jugar": "Juga →",
  "ac_h": "ArtCraft: com a Windows, però lliure",
  "ac_p": "Renou OS porta ArtCraft i té una categoria pròpia al menú. És una suite de programes lliures i gratuïts amb les mateixes interfícies, menús i dreceres que els programes de Windows més coneguts, i s'inclou per fer més fàcil el pas a Linux. Des d'ArtCraft Launcher s'instal·len i s'actualitzen amb un clic. Aquí tens l'equivalent de cada un:",
  "ac_win": "Equivalent a Windows",
  "ac_nota": "Són programes nous i encara en desenvolupament. Els noms dels programes de Windows són marques dels seus propietaris i només s'hi esmenten com a comparació.",
  "tot_h": "Tot el que necessita una entitat",
  "tot_p": "Programes lliures i coneguts, ja configurats en català.",
  "f1_h": "Oficina i tràmits", "f1_p": "LibreOffice amb corrector català, PDF, escàner, impressores i gestor de contrasenyes.",
  "f2_h": "Internet", "f2_p": "Firefox, Thunderbird, WhatsApp Web i Google Drive dins l'explorador de fitxers.",
  "f3_h": "Disseny", "f3_p": "GIMP, Inkscape i Scribus per a cartells, revistes i xarxes socials.",
  "f4_h": "Àudio i vídeo", "f4_p": "Audacity, Kid3, VLC i EasyEffects. Kdenlive i OBS, opcionals.",
  "f5_h": "Còpies de seguretat", "f5_p": "Déjà Dup, Timeshift i Syncthing perquè no es perdi res.",
  "f6_h": "Idiomes", "f6_p": "Català per defecte, castellà i anglès, a triar en arrencar.",
  "f7_h": "Accessibilitat", "f7_p": "Lector de pantalla Orca i opcions de text gran i contrast alt.",
  "f8_h": "Seguretat", "f8_p": "Actualitzacions de seguretat automàtiques, sense haver-hi de pensar.",
  "lleu_h": "Lleugera, com els ordinadors de tota la vida",
  "lleu_p": "Fa servir l'escriptori XFCE amb l'aspecte de Linux Mint: el menú a baix a l'esquerra, la barra de tasques i les finestres com a Windows. Amb poca memòria, apaga els efectes visuals tot sol.",
  "lleu_p2": "Es basa en Debian 13, un dels sistemes més estables del món.",
  "r1": "64 bits", "r1t": "Qualsevol ordinador dels últims 15 anys",
  "r2": "2 GB", "r2t": "de memòria (4 GB recomanats)",
  "r3": "15 GB", "r3t": "de disc per instal·lar-lo",
  "r4": "USB 4 GB", "r4t": "per provar-lo sense tocar res",
  "capt_h": "Així és Renou OS",
  "c1": "Menú d'arrencada, amb el talaiot i els idiomes.",
  "c2": "Pantalla d'arrencada.",
  "c3": "L'escriptori, amb els programes de Renou.",
  "c4": "L'instal·lador, pas a pas i en català.",
  "prova_h": "Prova-la sense instal·lar res",
  "prova_p": "Renou OS funciona des d'un USB: la proves i, si t'agrada, la instal·les amb un clic.",
  "tut_h": "Com fer el USB d'arrencada",
  "tut_p": "Necessites un USB de 4 GB o més. <strong>Tot el que hi hagi al USB s'esborrarà</strong>: copia abans el que vulguis guardar.",
  "tut": [
    ("Windows", "Amb Rufus (gratuït)", [
      'Baixa Rufus de <a href="https://rufus.ie/">rufus.ie</a> i obre\'l (no cal instal·lar-lo).',
      "Connecta el USB i tria'l a la primera llista («Dispositiu» o «Device»).",
      "Pitja el botó «SELECCIONAR» (o «SELECT») i tria la ISO de Renou OS que has baixat.",
      "Pitja «EMPEZAR» (o «START»). Si et pregunta com escriure la imatge, tria <strong>mode imatge DD</strong>.",
      "Accepta l'avís que s'esborrarà el USB i espera que la barra verda posi «PREPARADO» (o «READY»).",
    ]),
    ("Mac", "Amb balenaEtcher (gratuït)", [
      'Baixa balenaEtcher de <a href="https://etcher.balena.io/">etcher.balena.io</a> i arrossega\'l a Aplicacions.',
      "Obre'l i pitja «Flash from file»: tria la ISO de Renou OS.",
      "Connecta el USB i pitja «Select target» per triar-lo.",
      "Pitja «Flash!» i escriu la contrasenya del Mac quan te la demani.",
      "En acabar, si el Mac diu que no pot llegir el disc, pitja «Expulsa»: és normal.",
    ]),
    ("Android", "Amb EtchDroid (gratuït)", [
      'Instal·la EtchDroid des de <a href="https://play.google.com/store/apps/details?id=eu.depau.etchdroid">Google Play</a> o F-Droid.',
      "Connecta el USB al mòbil amb un adaptador OTG (USB-C o micro-USB).",
      "Obre EtchDroid, tria l'opció d'escriure una imatge (<em>Write image</em>) i selecciona la ISO de Renou OS.",
      "Tria el USB i dona-li permís quan el mòbil ho demani.",
      "Espera que acabi sense desconnectar res. Val la pena tenir el mòbil carregat.",
    ]),
  ],
  "tut_mac_arrenc": "Per arrencar des del USB: a la majoria d'ordinadors prem F12, F11, F8 o Esc en encendre; als Mac amb Intel, mantén premuda la tecla Opció (⌥). Els Mac amb xip Apple (M1 o posterior) no poden arrencar Renou OS.",
  "p1_h": "Descarrega la ISO", "p1_p": "Un sol fitxer. Quan estigui disponible, el trobaràs en aquesta pàgina.",
  "p1_p_desc": f"Un sol fitxer de {MIDA}, a Google Drive. Si avisa que no el pot analitzar, pitja per baixar-lo igualment.",
  "p2_h": "Grava-la en un USB", "p2_p": "Amb balenaEtcher o Rufus (Windows), o EtchDroid des del mòbil Android. USB de 4 GB o més.",
  "p3_h": "Arrenca des del USB", "p3_p": "Prem F12, F11, F8 o Esc en encendre (depèn de la marca) i tria el USB. Usuari: renou, contrasenya: live.",
  "avis": "<strong>Versió en proves.</strong> Funciona bé en els ordinadors on l'hem provada, però encara hi pot haver errors. Consulta els <a href=\"" + GITHUB + "/blob/main/docs/problemes-coneguts.md\">problemes coneguts</a>.",
  "preg_h": "Preguntes freqüents",
  "pr": [
   ("És gratuïta de veritat?", "Sí. Renou OS és programari lliure amb llicència MIT: la pots fer servir, copiar i repartir tant com vulguis, sense pagar res."),
   ("La puc instal·lar al costat de Windows?", "Sí. L'instal·lador et deixa conservar Windows, i en encendre l'ordinador tries quin vols fer servir."),
   ("Funcionarà en el meu ordinador vell?", "Si és de 64 bits i té 2 GB de memòria, molt probablement sí. Prova-la primer des del USB: no toca res del disc."),
   ("Els meus documents de Word i Excel s'obriran?", "Sí. LibreOffice obre i desa documents de Word, Excel i PowerPoint."),
   ("Qui hi ha darrere?", "L'Associació Renou, una entitat sense ànim de lucre del nord de Mallorca, i qui vulgui col·laborar a GitHub."),
   ("On demano ajuda?", "A la pàgina de <a href=\"" + GITHUB + "/blob/main/docs/suport.md\">suport</a> t'expliquem com fer-ho."),
  ],
  "peu_p": "Programari lliure amb llicència MIT. Un projecte de l'Associació Renou (Mallorca).",
  "l_notes": "Notes de la versió", "l_prob": "Problemes coneguts", "l_sup": "Suport", "l_inc": "Incidències", "l_llic": "Llicència",
  "doc_suf": "",
 },
 "es": {
  "lang": "es", "locale": "es_ES", "arrel": "../", "altre": "../",
  "title": "Renou OS · El sistema operativo para todos",
  "desc": "Renou OS es el sistema operativo libre y gratuito para todos: ligero, en catalán y castellano y fácil para quien viene de Windows. Basado en Debian, con herramientas pensadas para asociaciones, radios comunitarias y centros educativos.",
  "salta": "Saltar al contenido", "menu": "☰ Menú",
  "n_que": "Qué es", "n_prog": "Programas", "n_capt": "Capturas", "n_prova": "Pruébala", "n_preg": "Preguntas",
  "etiqueta": "Nueva · 1.0 «Talaiot» en pruebas",
  "h1": "El sistema operativo para todos",
  "heroi": "Renou OS es el sistema operativo libre y gratuito para <strong>todos</strong>: para casa, la escuela, el trabajo o la entidad. Convierte cualquier ordenador, también los antiguos o donados, en un equipo listo para trabajar, estudiar y crear. Y además trae <strong>herramientas pensadas para las asociaciones</strong>: gestión de socios y cuentas, radio comunitaria y mucho más. Es muy ligero y funciona con muy pocos recursos.",
  "punts": ["Para todos: casa, escuela, trabajo y entidades", "Da una segunda vida a ordenadores antiguos o donados", "Todo lo necesario, ya instalado y en catalán y castellano", "Fácil para quien viene de Windows"],
  "b_desc": "Descarga Renou OS", "b_aviat": "Descarga, muy pronto", "b_github": "Mírala en GitHub",
  "nota_desc": f"Versión {VERSIO} · ISO de {MIDA} · 64 bits. Es una versión de pruebas. "
               f"Google Drive avisa de que no puede analizar archivos tan grandes: pulsa el botón para descargarla igualmente. "
               f"<br><small>SHA-256: <code style=\"word-break:break-all\">{SHA256}</code></small>",
  "nota_aviat": "Ahora mismo se está probando en ordenadores reales. Muy pronto se podrá descargar aquí.",
  "alt_escriptori": "Escritorio de Renou OS con el fondo del talaiot y la cala, y los iconos de Jocs de Renou, ArtCraft e IAQ Gest",
  "qui_h": "Pensado para quien trabaja en su barrio",
  "qui_p": "Renou OS nace en la Associació Renou, en el norte de Mallorca, para dar a las entidades pequeñas lo mismo que tienen las grandes: un sistema que lo tiene todo, sin licencias ni cuotas e incluso en los ordenadores que otros descartan.",
  "q1_h": "Asociaciones", "q1_p": "Socios, cuotas, contabilidad, actas y subvenciones con IAQ-Gest, y toda la oficina para los trámites de cada día.",
  "q2_h": "Radios comunitarias", "q2_p": "RIARS de serie: programación, cuñas y emisión en directo por Internet, con las herramientas de audio necesarias.",
  "q3_h": "Centros educativos", "q3_p": "El perfil Educació (en preparación) añadirá herramientas para el aula, la radio escolar y recursos en catalán.",
  "prog_h": "Los programas de serie",
  "prog_p": "Enciendes el ordenador y ya están, en el escritorio y en el menú.",
  "riars_p": "Automatización de radio: música, cuñas, programas y emisión en directo.",
  "iaq_p": "Gestión integral de la asociación, con tu asistente de IA si quieres.",
  "art_p": "Suite creativa libre con las mismas interfaces que los programas de Windows.",
  "jocs_p": "Juegos con sabor mallorquín, a un clic desde el escritorio.",
  "mes_info": "Más información →", "jugar": "Jugar →",
  "ac_h": "ArtCraft: como en Windows, pero libre",
  "ac_p": "Renou OS trae ArtCraft y tiene una categoría propia en el menú. Es una suite de programas libres y gratuitos con las mismas interfaces, menús y atajos que los programas de Windows más conocidos, y se incluye para facilitar el paso a Linux. Desde ArtCraft Launcher se instalan y se actualizan con un clic. Aquí tienes el equivalente de cada uno:",
  "ac_win": "Equivalente en Windows",
  "ac_nota": "Son programas nuevos y todavía en desarrollo. Los nombres de los programas de Windows son marcas de sus propietarios y solo se citan como comparación.",
  "tot_h": "Todo lo que necesita una entidad",
  "tot_p": "Programas libres y conocidos, ya configurados en catalán y castellano.",
  "f1_h": "Oficina y trámites", "f1_p": "LibreOffice con corrector, PDF, escáner, impresoras y gestor de contraseñas.",
  "f2_h": "Internet", "f2_p": "Firefox, Thunderbird, WhatsApp Web y Google Drive dentro del explorador de archivos.",
  "f3_h": "Diseño", "f3_p": "GIMP, Inkscape y Scribus para carteles, revistas y redes sociales.",
  "f4_h": "Audio y vídeo", "f4_p": "Audacity, Kid3, VLC y EasyEffects. Kdenlive y OBS, opcionales.",
  "f5_h": "Copias de seguridad", "f5_p": "Déjà Dup, Timeshift y Syncthing para que no se pierda nada.",
  "f6_h": "Idiomas", "f6_p": "Catalán por defecto, castellano e inglés, a elegir al arrancar.",
  "f7_h": "Accesibilidad", "f7_p": "Lector de pantalla Orca y opciones de texto grande y alto contraste.",
  "f8_h": "Seguridad", "f8_p": "Actualizaciones de seguridad automáticas, sin tener que pensar en ello.",
  "lleu_h": "Ligera, como los ordenadores de toda la vida",
  "lleu_p": "Usa el escritorio XFCE con el aspecto de Linux Mint: el menú abajo a la izquierda, la barra de tareas y las ventanas como en Windows. Con poca memoria, apaga los efectos visuales él solo.",
  "lleu_p2": "Se basa en Debian 13, uno de los sistemas más estables del mundo.",
  "r1": "64 bits", "r1t": "Cualquier ordenador de los últimos 15 años",
  "r2": "2 GB", "r2t": "de memoria (4 GB recomendados)",
  "r3": "15 GB", "r3t": "de disco para instalarlo",
  "r4": "USB 4 GB", "r4t": "para probarlo sin tocar nada",
  "capt_h": "Así es Renou OS",
  "c1": "Menú de arranque, con el talaiot y los idiomas.",
  "c2": "Pantalla de arranque.",
  "c3": "El escritorio, con los programas de Renou.",
  "c4": "El instalador, paso a paso.",
  "prova_h": "Pruébala sin instalar nada",
  "prova_p": "Renou OS funciona desde un USB: la pruebas y, si te gusta, la instalas con un clic.",
  "tut_h": "Cómo hacer el USB de arranque",
  "tut_p": "Necesitas un USB de 4 GB o más. <strong>Todo lo que haya en el USB se borrará</strong>: copia antes lo que quieras guardar.",
  "tut": [
    ("Windows", "Con Rufus (gratuito)", [
      'Descarga Rufus de <a href="https://rufus.ie/">rufus.ie</a> y ábrelo (no hace falta instalarlo).',
      "Conecta el USB y elígelo en la primera lista («Dispositivo»).",
      "Pulsa «SELECCIONAR» y elige la ISO de Renou OS que has descargado.",
      "Pulsa «EMPEZAR». Si te pregunta cómo escribir la imagen, elige <strong>«Escribir en modo Imagen DD»</strong>.",
      "Acepta el aviso de que se borrará el USB y espera a que la barra ponga «PREPARADO».",
    ]),
    ("Mac", "Con balenaEtcher (gratuito)", [
      'Descarga balenaEtcher de <a href="https://etcher.balena.io/">etcher.balena.io</a> y arrástralo a Aplicaciones.',
      "Ábrelo y pulsa «Flash from file»: elige la ISO de Renou OS.",
      "Conecta el USB y pulsa «Select target» para elegirlo.",
      "Pulsa «Flash!» y escribe la contraseña del Mac cuando te la pida.",
      "Al terminar, si el Mac dice que no puede leer el disco, pulsa «Expulsar»: es normal.",
    ]),
    ("Android", "Con EtchDroid (gratuito)", [
      'Instala EtchDroid desde <a href="https://play.google.com/store/apps/details?id=eu.depau.etchdroid">Google Play</a> o F-Droid.',
      "Conecta el USB al móvil con un adaptador OTG (USB-C o micro-USB).",
      "Abre EtchDroid, elige la opción de escribir una imagen (<em>Write image</em>) y selecciona la ISO de Renou OS.",
      "Elige el USB y dale permiso cuando el móvil lo pida.",
      "Espera a que termine sin desconectar nada. Conviene tener el móvil cargado.",
    ]),
  ],
  "tut_mac_arrenc": "Para arrancar desde el USB: en la mayoría de ordenadores pulsa F12, F11, F8 o Esc al encender; en los Mac con Intel, mantén pulsada la tecla Opción (⌥). Los Mac con chip Apple (M1 o posterior) no pueden arrancar Renou OS.",
  "p1_h": "Descarga la ISO", "p1_p": "Un solo archivo. Cuando esté disponible, lo encontrarás en esta página.",
  "p1_p_desc": f"Un solo archivo de {MIDA}, en Google Drive. Si avisa de que no puede analizarlo, pulsa para descargarlo igualmente.",
  "p2_h": "Grábala en un USB", "p2_p": "Con balenaEtcher o Rufus (Windows), o EtchDroid desde el móvil Android. USB de 4 GB o más.",
  "p3_h": "Arranca desde el USB", "p3_p": "Pulsa F12, F11, F8 o Esc al encender (depende de la marca) y elige el USB. Usuario: renou, contraseña: live.",
  "avis": "<strong>Versión en pruebas.</strong> Funciona bien en los ordenadores donde la hemos probado, pero todavía puede haber errores. Consulta los <a href=\"" + GITHUB + "/blob/main/docs/problemes-coneguts.md#castellano\">problemas conocidos</a>.",
  "preg_h": "Preguntas frecuentes",
  "pr": [
   ("¿Es gratuita de verdad?", "Sí. Renou OS es software libre con licencia MIT: puedes usarla, copiarla y repartirla todo lo que quieras, sin pagar nada."),
   ("¿Puedo instalarla junto a Windows?", "Sí. El instalador te deja conservar Windows, y al encender el ordenador eliges cuál quieres usar."),
   ("¿Funcionará en mi ordenador viejo?", "Si es de 64 bits y tiene 2 GB de memoria, muy probablemente sí. Pruébala primero desde el USB: no toca nada del disco."),
   ("¿Se abrirán mis documentos de Word y Excel?", "Sí. LibreOffice abre y guarda documentos de Word, Excel y PowerPoint."),
   ("¿Quién hay detrás?", "La Associació Renou, una entidad sin ánimo de lucro del norte de Mallorca, y quien quiera colaborar en GitHub."),
   ("¿Dónde pido ayuda?", "En la página de <a href=\"" + GITHUB + "/blob/main/docs/suport.md#castellano\">soporte</a> te explicamos cómo hacerlo."),
  ],
  "peu_p": "Software libre con licencia MIT. Un proyecto de la Associació Renou (Mallorca).",
  "l_notes": "Notas de la versión", "l_prob": "Problemas conocidos", "l_sup": "Soporte", "l_inc": "Incidencias", "l_llic": "Licencia",
  "doc_suf": "#castellano",
 },
}

PLANTILLA = """<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="ca" href="{base}">
  <link rel="alternate" hreflang="es" href="{base}es/">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{locale}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{base}img/compartir.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#0B3C5D">
  <link rel="icon" href="{arrel}img/favicon.png" type="image/png">
  <link rel="apple-touch-icon" href="{arrel}img/apple-touch-icon.png">
  <link rel="stylesheet" href="{arrel}styles.css">
</head>
<body>
  <a class="salta" href="#contingut">{salta}</a>
  <header class="cabecera">
    <div class="contenidor cabecera-in">
      <a href="#" class="marca" aria-label="Renou OS"><img src="{arrel}img/logo.png" alt="Renou OS" width="160" height="46"></a>
      <button class="menu-boto" aria-expanded="false" aria-controls="menu">{menu}</button>
      <nav id="menu" class="menu" aria-label="Principal">
        <a href="#que">{n_que}</a>
        <a href="#programes">{n_prog}</a>
        <a href="#captures">{n_capt}</a>
        <a href="#prova">{n_prova}</a>{menu_desc}
        <a href="#preguntes">{n_preg}</a>
        <span class="idiomes">{idiomes}</span>
      </nav>
    </div>
  </header>

  <main id="contingut">
    <section class="heroi">
      <div class="contenidor heroi-in">
        <div>
          <span class="etiqueta">{etiqueta}</span>
          <h1>{h1}</h1>
          <p class="gran">{heroi}</p>
          <ul class="punts">{punts}</ul>
          <div class="botons">
            {boto_descarrega}
            <a class="boto boto-linia" href="{github}">{b_github}</a>
          </div>
          <p class="nota-petita">{nota}</p>
        </div>
        <div class="pantalla"><img src="{arrel}img/captura-escriptori.jpg" alt="{alt_escriptori}" width="1600" height="900"></div>
      </div>
    </section>

    <section id="que" class="seccio">
      <div class="contenidor">
        <div class="intro"><h2>{qui_h}</h2><p>{qui_p}</p></div>
        <div class="graella per-a-qui">
          <div class="targeta"><span class="emoji" aria-hidden="true">🤝</span><h3>{q1_h}</h3><p>{q1_p}</p></div>
          <div class="targeta"><span class="emoji" aria-hidden="true">📻</span><h3>{q2_h}</h3><p>{q2_p}</p></div>
          <div class="targeta"><span class="emoji" aria-hidden="true">🎒</span><h3>{q3_h}</h3><p>{q3_p}</p></div>
        </div>
      </div>
    </section>

    <section id="programes" class="seccio alt">
      <div class="contenidor">
        <div class="intro"><h2>{prog_h}</h2><p>{prog_p}</p></div>
        <div class="graella apps">
          <div class="targeta app"><img src="{arrel}img/app-riars.png" alt="" width="64" height="64"><div><h3>RIARS</h3><p>{riars_p}</p><a class="enllac" href="https://thorkelstlkr.github.io/RIARS-Renou-Integral-Automation-Radio-Solution-/">{mes_info}</a></div></div>
          <div class="targeta app"><img src="{arrel}img/app-iaqgest.png" alt="" width="64" height="64"><div><h3>IAQ-Gest</h3><p>{iaq_p}</p><a class="enllac" href="https://thorkelstlkr.github.io/iaq-gest/">{mes_info}</a></div></div>
          <div class="targeta app"><img src="{arrel}img/app-artcraft.png" alt="" width="64" height="64"><div><h3>ArtCraft</h3><p>{art_p}</p><a class="enllac" href="https://github.com/storytold/craft-launcher">{mes_info}</a></div></div>
          <div class="targeta app"><img src="{arrel}img/app-jocs.png" alt="" width="64" height="64"><div><h3>Jocs de Renou</h3><p>{jocs_p}</p><a class="enllac" href="https://www.renou.org/jocs">{jugar}</a></div></div>
        </div>
      </div>
    </section>

    <section id="artcraft" class="seccio">
      <div class="contenidor dues artcraft">
        <div><h2>{ac_h}</h2><p>{ac_p}</p></div>
        <div><ul class="equivalents"><li class="cap"><span>ArtCraft</span><span>{ac_win}</span></li><li><strong>PhotoCraft</strong><span>Photoshop</span></li><li><strong>LightCraft</strong><span>Lightroom</span></li><li><strong>VectorCraft</strong><span>Illustrator</span></li><li><strong>DesignCraft</strong><span>InDesign</span></li><li><strong>FilmCraft</strong><span>Premiere Pro</span></li><li><strong>EffectCraft</strong><span>After Effects</span></li><li><strong>AniCraft</strong><span>Animate</span></li><li><strong>SoundCraft</strong><span>Pro Tools</span></li><li><strong>WordCraft</strong><span>Word</span></li><li><strong>GridCraft</strong><span>Excel</span></li><li><strong>DeckCraft</strong><span>PowerPoint</span></li><li><strong>PdfCraft</strong><span>Acrobat</span></li><li><strong>MailCraft</strong><span>Outlook</span></li><li><strong>FigCraft</strong><span>Figma</span></li><li><strong>CADCraft</strong><span>AutoCAD</span></li><li><strong>SolidCraft</strong><span>SolidWorks</span></li><li><strong>TextureCraft</strong><span>Substance Painter</span></li><li><strong>MaterialCraft</strong><span>Substance Designer</span></li><li><strong>StencilCraft</strong><span>Silhouette Studio</span></li></ul><p class="nota-xips">{ac_nota} <a href="https://getartcraft.com/apps">getartcraft.com</a></p></div>
      </div>
    </section>

    <section class="seccio alt">
      <div class="contenidor">
        <div class="intro"><h2>{tot_h}</h2><p>{tot_p}</p></div>
        <div class="graella">
          <div class="targeta"><span class="emoji" aria-hidden="true">📄</span><h3>{f1_h}</h3><p>{f1_p}</p></div>
          <div class="targeta"><span class="emoji" aria-hidden="true">🌐</span><h3>{f2_h}</h3><p>{f2_p}</p></div>
          <div class="targeta"><span class="emoji" aria-hidden="true">🎨</span><h3>{f3_h}</h3><p>{f3_p}</p></div>
          <div class="targeta"><span class="emoji" aria-hidden="true">🎧</span><h3>{f4_h}</h3><p>{f4_p}</p></div>
          <div class="targeta"><span class="emoji" aria-hidden="true">💾</span><h3>{f5_h}</h3><p>{f5_p}</p></div>
          <div class="targeta"><span class="emoji" aria-hidden="true">🗣️</span><h3>{f6_h}</h3><p>{f6_p}</p></div>
          <div class="targeta"><span class="emoji" aria-hidden="true">♿</span><h3>{f7_h}</h3><p>{f7_p}</p></div>
          <div class="targeta"><span class="emoji" aria-hidden="true">🛡️</span><h3>{f8_h}</h3><p>{f8_p}</p></div>
        </div>
      </div>
    </section>

    <section class="seccio">
      <div class="contenidor dues">
        <div><h2>{lleu_h}</h2><p>{lleu_p}</p><p>{lleu_p2}</p></div>
        <ul class="requisits">
          <li><strong>{r1}</strong><span>{r1t}</span></li>
          <li><strong>{r2}</strong><span>{r2t}</span></li>
          <li><strong>{r3}</strong><span>{r3t}</span></li>
          <li><strong>{r4}</strong><span>{r4t}</span></li>
        </ul>
      </div>
    </section>

    <section id="captures" class="seccio alt">
      <div class="contenidor">
        <div class="intro"><h2>{capt_h}</h2></div>
        <div class="captures">
          <figure><img src="{arrel}img/captura-grub.jpg" alt="{c1}" loading="lazy" width="1600" height="900"><figcaption>{c1}</figcaption></figure>
          <figure><img src="{arrel}img/captura-arrencada.jpg" alt="{c2}" loading="lazy" width="1600" height="900"><figcaption>{c2}</figcaption></figure>
          <figure><img src="{arrel}img/captura-escriptori.jpg" alt="{c3}" loading="lazy" width="1600" height="900"><figcaption>{c3}</figcaption></figure>
          <figure><img src="{arrel}img/captura-installador.jpg" alt="{c4}" loading="lazy" width="1600" height="900"><figcaption>{c4}</figcaption></figure>
        </div>
      </div>
    </section>

    <section id="prova" class="seccio">
      <div class="contenidor">
        <div class="intro"><h2>{prova_h}</h2><p>{prova_p}</p></div>
        <div class="passos">
          <div class="targeta"><h3>{p1_h}</h3><p>{p1_p}</p>{boto_passos}</div>
          <div class="targeta"><h3>{p2_h}</h3><p>{p2_p}</p></div>
          <div class="targeta"><h3>{p3_h}</h3><p>{p3_p}</p></div>
        </div>
        <h3 class="tut-h">{tut_h}</h3>
        <p>{tut_p}</p>
        <div class="tutorials">
          {tutorials}
        </div>
        <p class="tut-nota">{tut_mac_arrenc}</p>
        <p class="avis">{avis}</p>
      </div>
    </section>

    <section id="preguntes" class="seccio alt">
      <div class="contenidor">
        <div class="intro"><h2>{preg_h}</h2></div>
        {preguntes}
      </div>
    </section>
  </main>

  <footer class="peu">
    <div class="contenidor peu-in">
      <div><img src="{arrel}img/logo.png" alt="Renou OS" width="120" height="35"><p>{peu_p}<br><a href="https://www.renou.org">renou.org</a></p></div>
      <nav aria-label="Enllaços">
        <a href="{github}">GitHub</a>
        <a href="{github}/blob/main/docs/notes-1.0.md{doc_suf}">{l_notes}</a>
        <a href="{github}/blob/main/docs/problemes-coneguts.md{doc_suf}">{l_prob}</a>
        <a href="{github}/blob/main/docs/suport.md{doc_suf}">{l_sup}</a>
        <a href="{github}/issues">{l_inc}</a>
        <a href="{github}/blob/main/LICENSE">{l_llic}</a>
      </nav>
    </div>
  </footer>
  <script src="{arrel}script.js"></script>
</body>
</html>
"""

def pagina(codi):
    t = dict(T[codi])
    t["base"], t["github"] = BASE, GITHUB
    t["url"] = BASE + ("" if codi == "ca" else "es/")
    t["idiomes"] = (
        f'<a href="{"" if codi == "ca" else "../"}" lang="ca"' + (' aria-current="page"' if codi == "ca" else "") + '>CA</a>'
        f'<a href="{"es/" if codi == "ca" else ""}" lang="es"' + (' aria-current="page"' if codi == "es" else "") + '>ES</a>')
    if DESCARREGA:
        t["boto_descarrega"] = f'<a class="boto boto-groc" href="{DESCARREGA}">⬇ {t["b_desc"]}</a>'
        t["nota"] = t["nota_desc"]
        t["p1_p"] = t["p1_p_desc"]
        t["menu_desc"] = f'\n        <a href="{DESCARREGA}"><strong>⬇ {t["b_desc"].split()[0]}</strong></a>'
        t["boto_passos"] = f'<p><a class="boto boto-groc boto-petit" href="{DESCARREGA}">⬇ {t["b_desc"]}</a></p>'
    else:
        t["boto_descarrega"] = f'<a class="boto boto-groc" href="#prova">{t["b_aviat"]}</a>'
        t["nota"] = t["nota_aviat"]
        t["boto_passos"] = ""
        t["menu_desc"] = ""
    t["tutorials"] = "\n          ".join(
        f'<details class="tutorial"><summary>{so} <span>{eina}</span></summary><ol>'
        + "".join(f"<li>{x}</li>" for x in passos) + "</ol></details>"
        for so, eina, passos in t.pop("tut"))
    t["punts"] = "".join(f"<li>{x}</li>" for x in t["punts"])
    t["preguntes"] = "\n        ".join(
        f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in t.pop("pr"))
    return PLANTILLA.format(**t)

if __name__ == "__main__":
    dir = Path(__file__).resolve().parent
    (dir / "index.html").write_text(pagina("ca"), encoding="utf-8")
    (dir / "es").mkdir(exist_ok=True)
    (dir / "es" / "index.html").write_text(pagina("es"), encoding="utf-8")
    print("web generada")
