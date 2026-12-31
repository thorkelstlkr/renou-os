# Alternativas a las piezas de LliureX sin licencia

Revisado el 2026-12-31. Para cada herramienta de LliureX que no declara licencia
(ver `LLIUREX.md`, grupo 3) se busca una alternativa libre que podamos tomar.

| Pieza de LliureX | Alternativa | Licencia | De dónde |
|---|---|---|---|
| `seb-linux` (modo examen) | **Next-Exam** (alumno + profesor; Linux, Windows y macOS), del Bildungsportal del ministerio de educación de Austria | GPL-3.0 | github.com/Bildungsportal/next-exam |
| `lliurex-guard` (filtro web) | **e2guardian** (proxy con filtro por categorías) o filtro por **DNS** (AdGuard Home), más **Timekpr-nExT** para el tiempo de uso | GPL-2.0 / GPL-3.0 / GPL-3.0 | e2guardian y timekpr-next están en Debian 13 |
| `lliurex-guard-data` (listas) | **Listas de la Université Toulouse Capitole (UT1)**: categorías (adultos, apuestas, violencia...), muy usadas en centros educativos de Francia | CC BY-SA 4.0 | github.com/olbat/ut1-blacklists |
| `lliurex-chboot` (restaurar aulas) | **overlayroot** o **bilibop-lockfs** (equipo "congelado": todo se borra al reiniciar); para restaurar imágenes completas, **LINBO 7** (linuxmuster.net, centros de Alemania) o **Clonezilla** | GPL | overlayroot, bilibop-lockfs y clonezilla en Debian 13; github.com/linuxmuster/linuxmuster-linbo7 |
| `zero-center` (instaladores) | **Tienda de LliureX** (Store + Rebost, ya tomada) y **mintinstall** (Gestor de software de Mint) | GPL-3.0 / GPL-2+ | `educacio/lliurex/`; github.com/linuxmint/mintinstall |
| `lliurex-up` (actualizador) | **mintupdate** (Gestor de actualizaciones de Mint, el del escudo) + unattended-upgrades | GPL-3+ | github.com/linuxmint/mintupdate |
| `lliurex-shutdowner` (apagar aulas) | **Epoptes** (ya tomado) y **Veyon** apagan los equipos del aula; apagados programados con **Taskscheduler** (ya tomado) | GPL | Veyon en Debian 13 |
| `bell-scheduler` (timbres) | Se monta con **Taskscheduler** (ya tomado) reproduciendo un sonido a las horas fijadas | GPL-3.0 | — |
| `accesshelper` (accesibilidad) | `python3-llxaccessibility` (ya tomado) + ajustes de accesibilidad de Cinnamon + Orca | GPL | — |
| `piper-tts-voices` (voces) | Motor **Piper** + voces catalanas **upc_ona** y **upc_pau** (catalán central) | GPL-3.0 (motor) / CC BY-SA 3.0 ES (voces) | github.com/OHF-Voice/piper1-gpl; huggingface.co/rhasspy/piper-voices |
| (extra) voz **balear** | **Matxa** del Projecte Aina (BSC): voces en balear, central, nord-occidental y valencià | GPL-3.0, pero las voces **solo para uso no comercial** (derechos de los locutores) | huggingface.co/projecte-aina/matxa-tts-cat-multiaccent |
| `lliurex-remote-agent` (asistencia) | **RustDesk** (ya previsto) | AGPL-3.0 | github.com/rustdesk/rustdesk |
| `lliurex-easy-sites` | No hace falta: no se identifica una necesidad equivalente | — | — |

## Notas
- **Voces del Projecte Aina (Matxa) — DECIDIDO (Kike, 2026-12-31):** se usan las
  voces de Aina, **de serie**, porque Renou OS no tiene propósito comercial. La
  voz balear es la predeterminada. Se incluye su licencia y un aviso visible:
  las voces son libres para uso no comercial y su uso comercial requiere licencia
  de los locutores. La licencia MIT de Renou OS **no** se aplica a las voces.
  Piper (upc_ona/upc_pau) queda como respaldo libre sin restricciones.
- **Hallazgo importante — LMDE 7:** Linux Mint publica una edición basada en
  **Debian 13** (LMDE 7 "Gigi", octubre de 2025) con Cinnamon y todas sus
  herramientas (mintupdate, mintinstall, mintwelcome, temas Mint-Y, instalador),
  todas con licencia GPL. Resuelve lo que en el diseño estaba como "no está en
  Debian": se pueden tomar sus paquetes tal cual. Ver la propuesta en `DISENO.md`.
