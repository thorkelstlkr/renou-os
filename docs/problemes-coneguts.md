# Problemes coneguts · Problemas conocidos — Renou OS 1.0 Talaiot

[Català](#català) · [Castellano](#castellano)

Llista actualitzada a mesura que es troben i s'arreglen. Per a la resta d'incidències obertes:
[GitHub Issues](https://github.com/thorkelstlkr/renou-os/issues).

## Català

### Versió beta (en proves)

| Problema | Solució o estat |
|---|---|
| Encara no hi ha pantalla de benvinguda ni perfils (Gestió, Ràdio, Educació). | En preparació per a la 1.0. |
| Encara no hi són AutoFirma, Telegram, RustDesk ni Tailscale. | En preparació. Mentrestant es poden instal·lar des de les seves webs oficials. |
| Kdenlive, OBS i Cinnamon no es poden instal·lar des de la benvinguda. | Arribarà amb la pantalla de benvinguda. Ara: `sudo apt install kdenlive obs-studio`. |
| Al USB en viu, la pantalla es bloquejava i demanava una contrasenya. | Arreglat per a la propera ISO. Usuari `renou`, contrasenya `live`. |
| A la beta 2, al menú d'arrencada la barra groga tapa una mica l'opció de sota. | Arreglat per a la propera ISO. Es pot triar igual amb les fletxes. |
| A la beta 2, els enllaços de la benvinguda de l'instal·lador no s'obrien. | Arreglat per a la propera ISO. |
| Algunes targetes wifi Broadcom antigues necessiten un controlador que no ve inclòs. | Obre una incidència amb el resultat de `lspci \| grep -i net`. |
| La ISO fa més de 2 GB i GitHub no la pot publicar en un sol fitxer. | Es publicarà en un altre allotjament (Google Drive de Renou). |

### Arreglat a la beta 2

- El wifi no detectava cap xarxa (faltava `wpasupplicant`).
- Faltaven acceleració gràfica, suspendre, formats de disc de Windows, impressores en xarxa i vídeo a Firefox.
- El menú mostrava el logotip de Debian i el logotip de l'instal·lador sortia deformat.

## Castellano

### Versión beta (en pruebas)

| Problema | Solución o estado |
|---|---|
| Todavía no hay pantalla de bienvenida ni perfiles (Gestió, Ràdio, Educació). | En preparación para la 1.0. |
| Todavía no están AutoFirma, Telegram, RustDesk ni Tailscale. | En preparación. Mientras, se pueden instalar desde sus webs oficiales. |
| Kdenlive, OBS y Cinnamon no se pueden instalar desde la bienvenida. | Llegará con la pantalla de bienvenida. Ahora: `sudo apt install kdenlive obs-studio`. |
| En el USB en vivo, la pantalla se bloqueaba y pedía una contraseña. | Arreglado para la próxima ISO. Usuario `renou`, contraseña `live`. |
| En la beta 2, en el menú de arranque la barra amarilla tapa un poco la opción de debajo. | Arreglado para la próxima ISO. Se puede elegir igual con las flechas. |
| En la beta 2, los enlaces de la bienvenida del instalador no se abrían. | Arreglado para la próxima ISO. |
| Algunas tarjetas wifi Broadcom antiguas necesitan un controlador que no viene incluido. | Abre una incidencia con el resultado de `lspci \| grep -i net`. |
| La ISO pasa de 2 GB y GitHub no puede publicarla en un solo archivo. | Se publicará en otro alojamiento (Google Drive de Renou). |

### Arreglado en la beta 2

- El wifi no detectaba ninguna red (faltaba `wpasupplicant`).
- Faltaban aceleración gráfica, suspender, formatos de disco de Windows, impresoras en red y vídeo en Firefox.
- El menú mostraba el logo de Debian y el logo del instalador salía deformado.
