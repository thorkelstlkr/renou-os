# Lo que tomamos de LliureX

LliureX (Generalitat Valenciana, github.com/lliurex) tiene 583 repositorios;
**136 declaran una licencia libre**. Revisado el 2026-12-31. Criterio de Kike:
"toma lo que se pueda tomar y ya adaptaremos lo que necesitemos".

**Código copiado (grupos 1 y 2) en `educacio/lliurex/`, sin modificar.**

Reglas:
- Solo se toma código con **licencia libre declarada** (GPL, LGPL, AGPL, MIT).
  Sin licencia explícita no se copia: se pide permiso al equipo de LliureX.
- Se toma de la rama `debian/noble` (Ubuntu 24.04, la más cercana a Debian 13).
- Se mantiene la licencia original y se acredita a LliureX en cada paquete
  y en la página "Quant a" de Renou OS. Los cambios se publican igual.

## 1. Se toma tal cual o casi (GPL, sin dependencias de su infraestructura)

| Repo | Licencia | Para qué en Renou OS |
|---|---|---|
| `epoptes` + `epoptes-client-register` | GPL-3.0 | Control de las pantallas del aula (versión mejorada de LliureX) |
| `taskscheduler` + `python3-taskscheduler` | GPL-3.0 | Tareas programadas del centro: apagados, avisos (usa `at`) |
| `rebost` + `python3-rebost` | GPL-3.0 | Motor de la tienda de programas (AppStream) |
| `store` | GPL-3.0 | Tienda de programas gráfica (quitar el complemento de KRunner, que es de KDE) |
| `python3-appimagemanager` | GPL-3.0 | Instalar y actualizar AppImages (Arduino IDE, Zotero...) |
| `python3-repoman` | GPL-3.0 | Gestionar orígenes de software |
| `python3-llxaccessibility` | GPL-3.0 | Base del asistente de accesibilidad |
| `python3-qtextrawidgets` | GPL-3.0 | Componentes de interfaz que usan sus programas |
| `llx-edition-studio` | GPL-3.0 | Grabar y editar vídeotutoriales (profesorado) |
| `lliurex-deskreen` | GPL-3.0 | Usar una tablet o móvil como segunda pantalla |
| `lliurex-jclic-biblio-shared` | GPL-3.0 | Compartir la biblioteca de actividades JClic en el centro |
| `pyromaths-qt` | GPL-3.0 | Generador de ejercicios de matemáticas |
| `fet` | AGPL-3.0 | Horarios del centro: se usa el paquete de Debian (no se copia, pesa 400 MB) |
| `zero-fp`, `zero-lliurex-musica`, `zero-installer-kids`, `zero-installer-resourceapps`, `zero-lliurex-luanti`, `zero-lliurex-gambas3`, `zero-lliurex-pdfsam`, `zero-lliurex-soundshow`, `zero-lliurex-beam-studio` | GPL-3.0 | Recetas de instalación de programas educativos: se reaprovechan como "programas opcionales" del asistente |

## 2. Se toma adaptándolo (dependen de n4d, KDE o de la red de la GVA)

| Repo | Licencia | Qué hay que cambiar |
|---|---|---|
| `lliurex-up-auto-upgrade` | GPL-3.0 | Depende de n4d y de lliurex-up (sin licencia): tomar la idea, usar unattended-upgrades |
| `lliurex-login-control` | GPL-3.0 | Ligado a la wifi y a la identificación de la GVA: tomar solo las opciones de inicio de sesión |
| `lliurex-permission-control` | GPL-3.0 | Revisar dependencias de n4d |
| `bell-scheduler-plasmoid` | GPL-3.0 | Es un widget de KDE; el programa de timbres que controla no tiene licencia (pedir) |
| `kwin-colorcorrection-effect`, `kwin-script-mouseframe`, `kwin-script-mousestrip`, `kwin-script-rgbfilter` | GPL-3.0 | Ayudas visuales (daltonismo, resaltar el ratón) para KWin; en Cinnamon hay que rehacerlas |

## 3. Interesan pero NO tienen licencia declarada: pedir permiso

`seb-linux` (modo examen, Safe Exam Browser), `lliurex-guard` y `lliurex-guard-data`
(filtro de webs y listas de dominios), `accesshelper` (asistente de accesibilidad),
`lliurex-chboot` y `chboot-partition-roller` (restaurar los equipos del aula),
`zero-center` (centro de instaladores), `lliurex-up` (actualizador),
`lliurex-shutdowner` (apagado de las aulas), `piper-tts-voices` (voces en catalán),
`lliurex-remote-agent`, `lliurex-easy-sites`.

## 4. No se toma

Lo específico de la Generalitat Valenciana (`lliurex-gva-gate`, `lliurex-wifi-gva-control`,
`client-register`, carros de portátiles con ADI), los widgets de KDE sin
equivalente útil y los paquetes que son copias de programas que ya están en Debian
(`samba`, `veyon-noble`, `flatpak-backport`...).
