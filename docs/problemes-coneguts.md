# Problemes coneguts · Problemas conocidos — Renou OS 1.0 Talaiot

[Català](#català) · [Castellano](#castellano)

Llista actualitzada a mesura que es troben i s'arreglen. Per a la resta d'incidències obertes:
[GitHub Issues](https://github.com/thorkelstlkr/renou-os/issues).

## Català

### Versió beta (en proves)

| Problema | Solució o estat |
|---|---|
| A la beta 4, a la pantalla de benvinguda la tecla Intro no passa al pas següent. | Arreglat per a la propera ISO. Usau el botó «Següent». |
| Encara no hi són AutoFirma, Telegram, RustDesk ni Tailscale. | En preparació. Mentrestant es poden instal·lar des de les seves webs oficials. |
| Algunes targetes wifi Broadcom antigues necessiten un controlador que no ve inclòs. | Obre una incidència amb el resultat de `lspci \| grep -i net`. |
| Google Drive avisa que no pot analitzar la ISO perquè és massa grossa. | És normal amb fitxers grossos: pitjau el botó per baixar-la igualment i comprovau la suma SHA-256. |

### Arreglat a la beta 4

- Pantalla de benvinguda amb perfils (Gestió, Ràdio, Educació), programes opcionals (Kdenlive, OBS, Cinnamon, Chromium), còpies i ajuda.
- Al USB en viu la pantalla ja no es bloqueja (usuari `renou`, contrasenya `live`).
- Menú d'arrencada: la barra groga ja no tapa l'opció de sota.
- Els enllaços de la benvinguda de l'instal·lador ja s'obren.
- Categoria ArtCraft pròpia al menú.

### Arreglat a la beta 2

- El wifi no detectava cap xarxa (faltava `wpasupplicant`).
- Faltaven acceleració gràfica, suspendre, formats de disc de Windows, impressores en xarxa i vídeo a Firefox.
- El menú mostrava el logotip de Debian i el logotip de l'instal·lador sortia deformat.

## Castellano

### Versión beta (en pruebas)

| Problema | Solución o estado |
|---|---|
| En la beta 4, en la pantalla de bienvenida la tecla Intro no pasa al paso siguiente. | Arreglado para la próxima ISO. Usad el botón «Següent / Siguiente». |
| Todavía no están AutoFirma, Telegram, RustDesk ni Tailscale. | En preparación. Mientras, se pueden instalar desde sus webs oficiales. |
| Algunas tarjetas wifi Broadcom antiguas necesitan un controlador que no viene incluido. | Abre una incidencia con el resultado de `lspci \| grep -i net`. |
| Google Drive avisa de que no puede analizar la ISO porque es demasiado grande. | Es normal con archivos grandes: pulsa el botón para descargarla igualmente y comprueba la suma SHA-256. |

### Arreglado en la beta 4

- Pantalla de bienvenida con perfiles (Gestió, Ràdio, Educació), programas opcionales (Kdenlive, OBS, Cinnamon, Chromium), copias y ayuda.
- En el USB en vivo la pantalla ya no se bloquea (usuario `renou`, contraseña `live`).
- Menú de arranque: la barra amarilla ya no tapa la opción de debajo.
- Los enlaces de la bienvenida del instalador ya se abren.
- Categoría ArtCraft propia en el menú.

### Arreglado en la beta 2

- El wifi no detectaba ninguna red (faltaba `wpasupplicant`).
- Faltaban aceleración gráfica, suspender, formatos de disco de Windows, impresoras en red y vídeo en Firefox.
- El menú mostraba el logo de Debian y el logo del instalador salía deformado.
