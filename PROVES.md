# Proves de Renou OS · Pruebas de Renou OS

[Català](#català) · [Castellano](#castellano)

---

## Català

Llista de comprovació per decidir si una versió és **estable**. Mentre no les passi
totes, la versió es diu «beta» (per exemple, *1.0 Talaiot beta*).

**Com s'usa**
1. Copia la fitxa de l'ordinador (més avall) per a cada ordinador que provis.
2. Marca cada punt amb `[x]` si funciona. Si falla, deixa'l en blanc i obre una
   incidència a GitHub (*Issues*) amb el número del punt (p. ex. «A3 falla al portàtil HP»).
3. Si un punt no es pot provar en aquell ordinador (no té Bluetooth, per exemple),
   escriu `n/a`.

### Fitxa de l'ordinador

| Dada | Valor |
|---|---|
| Ordinador / model | |
| Any aproximat | |
| Memòria RAM | |
| Processador | |
| Gràfica (Intel / AMD / NVIDIA) | |
| Arrencada (BIOS antiga / UEFI / UEFI amb Secure Boot) | |
| Versió de Renou OS provada | |
| Qui prova i data | |

### A. Arrencada des del USB

- [ ] A1. Surt el menú d'arrencada amb el talaiot i el fons de mar.
- [ ] A2. «Renou OS 1.0 Talaiot (en viu)» arriba a l'escriptori en català.
- [ ] A3. Idioma castellà: arriba a l'escriptori en castellà.
- [ ] A4. Idioma anglès: arriba a l'escriptori en anglès.
- [ ] A5. Es veu l'animació d'arrencada (talaiot i punts grocs), no text negre.
- [ ] A6. Si falla l'arrencada normal, «mode segur» arriba a l'escriptori.
- [ ] A7. El teclat escriu bé ñ, ç, accents i `·` (punt volat).
- [ ] A8. Hora i data correctes (zona de Madrid).

### B. Maquinari

- [ ] B1. Wifi: es connecta a una xarxa amb contrasenya.
- [ ] B2. Cable de xarxa: connecta sense fer res.
- [ ] B3. So pels altaveus.
- [ ] B4. So pels auriculars (i canvia sol en connectar-los).
- [ ] B5. Micròfon intern o USB (es grava amb Audacity).
- [ ] B6. Càmera web (es veu en una videotrucada de Jitsi).
- [ ] B7. Pantalla a la resolució correcta; brillantor amb les tecles (portàtils).
- [ ] B8. Segona pantalla o projector.
- [ ] B9. Bateria: es veu el percentatge (portàtils).
- [ ] B10. Suspendre i despertar: torna a l'escriptori amb wifi i so.
- [ ] B11. Bluetooth: es connecta un auricular o un ratolí.
- [ ] B12. Impressora: imprimeix una pàgina (USB o wifi).
- [ ] B13. Escàner: escaneja amb «Escaneig simple».
- [ ] B14. Memòria USB i disc extern: es veuen i es poden obrir.

### C. Instal·lació

- [ ] C1. «Instal·lar Renou OS» del menú d'arrencada obre l'instal·lador sol.
- [ ] C2. La icona «Instal·la Renou OS» de l'escriptori també l'obre.
- [ ] C3. L'instal·lador té la marca Renou i les diapositives amb text.
- [ ] C4. Instal·lació en un disc buit (esborrant-ho tot).
- [ ] C5. Instal·lació al costat de Windows: després es pot triar Windows o Renou OS en arrencar.
- [ ] C6. Instal·lat en un ordinador amb UEFI.
- [ ] C7. Instal·lat en un ordinador amb BIOS antiga.
- [ ] C8. Després d'instal·lar, arrenca sense el USB.
- [ ] C9. L'usuari i la contrasenya triats funcionen a la pantalla d'entrada.
- [ ] C10. L'idioma i el teclat triats es mantenen.
- [ ] C11. Temps d'instal·lació (apunta'l): ______ minuts.

### D. Escriptori i aspecte

- [ ] D1. Pantalla d'entrada amb el fons de Renou i el logotip.
- [ ] D2. Panell inferior amb menú, botons ràpids, rellotge i icones del sistema.
- [ ] D3. El menú (botó de Renou) obre, cerca programes i mostra els preferits.
- [ ] D4. A l'escriptori hi ha IAQ Gest, ArtCraft i Jocs de Renou, i s'obren sense avisos.
- [ ] D5. Fons de pantalla de Renou; es pot canviar pel nocturn o el minimalista.
- [ ] D6. Finestres i icones amb aspecte de Linux Mint.

### E. Programes propis

- [ ] E1. RIARS s'obre, reprodueix música i programa una falca.
- [ ] E2. RIARS emet en directe a un servidor de ràdio per Internet.
- [ ] E3. IAQ-Gest s'obre, dona d'alta un soci i el troba després de reiniciar.
- [ ] E4. ArtCraft: la icona instal·la la suite i els seus programes s'obren.
- [ ] E5. Jocs de Renou obre renou.org/jocs.

### F. Oficina i tràmits

- [ ] F1. LibreOffice Writer obre i desa un `.docx` fet amb Word sense descompondre'l.
- [ ] F2. LibreOffice Calc obre i desa un `.xlsx` fet amb Excel.
- [ ] F3. El corrector en català marca errors (i el castellà, en canviar l'idioma).
- [ ] F4. Exportar a PDF i obrir-lo amb el visor.
- [ ] F5. Ajuntar o reordenar pàgines d'un PDF (PDF Arranger).
- [ ] F6. AutoFirma signa un PDF amb el certificat de la FNMT.
- [ ] F7. Un tràmit real amb certificat (seu electrònica del Govern, ATIB o Hisenda).
- [ ] F8. KeePassXC desa i recupera una contrasenya.

### G. Internet i comunicació

- [ ] G1. Firefox navega i reprodueix vídeos (YouTube).
- [ ] G2. Thunderbird configura un compte de correu real i envia i rep.
- [ ] G3. WhatsApp Web s'obre i es vincula amb el mòbil.
- [ ] G4. Videotrucada de Jitsi amb so i càmera.
- [ ] G5. Google Drive (Comptes en línia) es veu a l'explorador de fitxers.

### H. Còpies de seguretat

- [ ] H1. «Còpies de seguretat» (Déjà Dup) fa una còpia a un disc extern.
- [ ] H2. Es restaura un fitxer esborrat des d'aquesta còpia.
- [ ] H3. Timeshift crea un punt de restauració del sistema.

### I. Pantalla de benvinguda i perfils
*(quan existeixi la pantalla de benvinguda)*

- [ ] I1. Apareix la primera vegada que s'entra.
- [ ] I2. Activar el perfil Gestió.
- [ ] I3. Activar el perfil Ràdio.
- [ ] I4. Activar el perfil Educació.
- [ ] I5. Instal·lar Kdenlive des de la benvinguda.
- [ ] I6. Instal·lar OBS des de la benvinguda.
- [ ] I7. Instal·lar Cinnamon (opcional) i entrar-hi.

### J. Lleugeresa
*(sobretot a l'ordinador vell)*

- [ ] J1. Memòria usada només en arrencar (apunta-la, `Gestor de tasques`): ______ MB.
- [ ] J2. Temps d'arrencada fins a l'escriptori: ______ segons.
- [ ] J3. Amb Firefox (3 pestanyes) i LibreOffice oberts alhora, va fluid.
- [ ] J4. Amb menys de 3,5 GB de RAM, els efectes visuals s'apaguen sols.

### K. Actualitzacions i seguretat

- [ ] K1. Les actualitzacions de seguretat s'instal·len soles (mira-ho l'endemà).
- [ ] K2. Actualitzar a mà amb el gestor d'actualitzacions funciona.
- [ ] K3. Avís de versió nova de RIARS, IAQ-Gest o ArtCraft *(quan existeixi)*.

### L. Accessibilitat

- [ ] L1. El lector de pantalla Orca llegeix el menú i les finestres.
- [ ] L2. Es pot fer el text més gran i activar el contrast alt.

### M. Prova amb persones reals

Dues o tres persones d'associacions, millor si vénen de Windows i no són informàtiques,
la fan servir una o dues setmanes en la seva feina de cada dia.

| Persona / associació | Dies d'ús | On s'ha encallat | Què troba a faltar | Ha necessitat ajuda per a… |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

### Quan és estable

La versió és **estable** quan:

- [ ] Arrenca i s'instal·la a tots els ordinadors de prova (blocs A i C).
- [ ] No hi ha cap error que faci perdre dades o deixi l'ordinador sense arrencar.
- [ ] Funciona l'essencial: RIARS, IAQ-Gest, oficina, AutoFirma, Internet i impressió
      (E1–E3, F1–F2, F6, G1–G2, B12).
- [ ] Les persones de prova poden treballar sense demanar ajuda per al bàsic.
- [ ] Els errors petits que queden estan apuntats a GitHub i cap no és greu.

---

## Castellano

Lista de comprobación para decidir si una versión es **estable**. Mientras no las pase
todas, la versión se llama «beta» (por ejemplo, *1.0 Talaiot beta*).

**Cómo se usa**
1. Copia la ficha del ordenador (más abajo) para cada ordenador que pruebes.
2. Marca cada punto con `[x]` si funciona. Si falla, déjalo en blanco y abre una
   incidencia en GitHub (*Issues*) con el número del punto (p. ej. «A3 falla en el portátil HP»).
3. Si un punto no se puede probar en ese ordenador (no tiene Bluetooth, por ejemplo),
   escribe `n/a`.

### Ficha del ordenador

| Dato | Valor |
|---|---|
| Ordenador / modelo | |
| Año aproximado | |
| Memoria RAM | |
| Procesador | |
| Gráfica (Intel / AMD / NVIDIA) | |
| Arranque (BIOS antigua / UEFI / UEFI con Secure Boot) | |
| Versión de Renou OS probada | |
| Quién prueba y fecha | |

### A. Arranque desde el USB

- [ ] A1. Sale el menú de arranque con el talaiot y el fondo de mar.
- [ ] A2. «Renou OS 1.0 Talaiot (en viu)» llega al escritorio en catalán.
- [ ] A3. Idioma castellano: llega al escritorio en castellano.
- [ ] A4. Idioma inglés: llega al escritorio en inglés.
- [ ] A5. Se ve la animación de arranque (talaiot y puntos amarillos), no texto negro.
- [ ] A6. Si falla el arranque normal, el «mode segur» llega al escritorio.
- [ ] A7. El teclado escribe bien ñ, ç, acentos y `·` (punto volado).
- [ ] A8. Hora y fecha correctas (zona de Madrid).

### B. Hardware

- [ ] B1. Wifi: se conecta a una red con contraseña.
- [ ] B2. Cable de red: conecta sin hacer nada.
- [ ] B3. Sonido por los altavoces.
- [ ] B4. Sonido por los auriculares (y cambia solo al conectarlos).
- [ ] B5. Micrófono interno o USB (se graba con Audacity).
- [ ] B6. Webcam (se ve en una videollamada de Jitsi).
- [ ] B7. Pantalla a la resolución correcta; brillo con las teclas (portátiles).
- [ ] B8. Segunda pantalla o proyector.
- [ ] B9. Batería: se ve el porcentaje (portátiles).
- [ ] B10. Suspender y despertar: vuelve al escritorio con wifi y sonido.
- [ ] B11. Bluetooth: se conecta un auricular o un ratón.
- [ ] B12. Impresora: imprime una página (USB o wifi).
- [ ] B13. Escáner: escanea con «Escaneo simple».
- [ ] B14. Memoria USB y disco externo: se ven y se pueden abrir.

### C. Instalación

- [ ] C1. «Instal·lar Renou OS» del menú de arranque abre el instalador solo.
- [ ] C2. El icono «Instal·la Renou OS» del escritorio también lo abre.
- [ ] C3. El instalador tiene la marca Renou y las diapositivas con texto.
- [ ] C4. Instalación en un disco vacío (borrándolo todo).
- [ ] C5. Instalación junto a Windows: después se puede elegir Windows o Renou OS al arrancar.
- [ ] C6. Instalado en un ordenador con UEFI.
- [ ] C7. Instalado en un ordenador con BIOS antigua.
- [ ] C8. Después de instalar, arranca sin el USB.
- [ ] C9. El usuario y la contraseña elegidos funcionan en la pantalla de entrada.
- [ ] C10. El idioma y el teclado elegidos se mantienen.
- [ ] C11. Tiempo de instalación (apúntalo): ______ minutos.

### D. Escritorio y aspecto

- [ ] D1. Pantalla de entrada con el fondo de Renou y el logotipo.
- [ ] D2. Panel inferior con menú, botones rápidos, reloj e iconos del sistema.
- [ ] D3. El menú (botón de Renou) abre, busca programas y muestra los favoritos.
- [ ] D4. En el escritorio están IAQ Gest, ArtCraft y Jocs de Renou, y se abren sin avisos.
- [ ] D5. Fondo de pantalla de Renou; se puede cambiar por el nocturno o el minimalista.
- [ ] D6. Ventanas e iconos con aspecto de Linux Mint.

### E. Programas propios

- [ ] E1. RIARS se abre, reproduce música y programa una cuña.
- [ ] E2. RIARS emite en directo a un servidor de radio por Internet.
- [ ] E3. IAQ-Gest se abre, da de alta un socio y lo encuentra después de reiniciar.
- [ ] E4. ArtCraft: el icono instala la suite y sus programas se abren.
- [ ] E5. Jocs de Renou abre renou.org/jocs.

### F. Oficina y trámites

- [ ] F1. LibreOffice Writer abre y guarda un `.docx` hecho con Word sin descomponerlo.
- [ ] F2. LibreOffice Calc abre y guarda un `.xlsx` hecho con Excel.
- [ ] F3. El corrector en catalán marca errores (y el castellano, al cambiar el idioma).
- [ ] F4. Exportar a PDF y abrirlo con el visor.
- [ ] F5. Unir o reordenar páginas de un PDF (PDF Arranger).
- [ ] F6. AutoFirma firma un PDF con el certificado de la FNMT.
- [ ] F7. Un trámite real con certificado (sede electrónica del Govern, ATIB o Hacienda).
- [ ] F8. KeePassXC guarda y recupera una contraseña.

### G. Internet y comunicación

- [ ] G1. Firefox navega y reproduce vídeos (YouTube).
- [ ] G2. Thunderbird configura una cuenta de correo real y envía y recibe.
- [ ] G3. WhatsApp Web se abre y se vincula con el móvil.
- [ ] G4. Videollamada de Jitsi con sonido y cámara.
- [ ] G5. Google Drive (Cuentas en línea) se ve en el explorador de archivos.

### H. Copias de seguridad

- [ ] H1. «Copias de seguridad» (Déjà Dup) hace una copia en un disco externo.
- [ ] H2. Se restaura un archivo borrado desde esa copia.
- [ ] H3. Timeshift crea un punto de restauración del sistema.

### I. Pantalla de bienvenida y perfiles
*(cuando exista la pantalla de bienvenida)*

- [ ] I1. Aparece la primera vez que se entra.
- [ ] I2. Activar el perfil Gestió.
- [ ] I3. Activar el perfil Ràdio.
- [ ] I4. Activar el perfil Educació.
- [ ] I5. Instalar Kdenlive desde la bienvenida.
- [ ] I6. Instalar OBS desde la bienvenida.
- [ ] I7. Instalar Cinnamon (opcional) y entrar en él.

### J. Ligereza
*(sobre todo en el ordenador viejo)*

- [ ] J1. Memoria usada nada más arrancar (apúntala, «Gestor de tareas»): ______ MB.
- [ ] J2. Tiempo de arranque hasta el escritorio: ______ segundos.
- [ ] J3. Con Firefox (3 pestañas) y LibreOffice abiertos a la vez, va fluido.
- [ ] J4. Con menos de 3,5 GB de RAM, los efectos visuales se apagan solos.

### K. Actualizaciones y seguridad

- [ ] K1. Las actualizaciones de seguridad se instalan solas (míralo al día siguiente).
- [ ] K2. Actualizar a mano con el gestor de actualizaciones funciona.
- [ ] K3. Aviso de nueva versión de RIARS, IAQ-Gest o ArtCraft *(cuando exista)*.

### L. Accesibilidad

- [ ] L1. El lector de pantalla Orca lee el menú y las ventanas.
- [ ] L2. Se puede agrandar el texto y activar el alto contraste.

### M. Prueba con personas reales

Dos o tres personas de asociaciones, mejor si vienen de Windows y no son informáticas,
la usan una o dos semanas en su trabajo diario.

| Persona / asociación | Días de uso | Dónde se ha atascado | Qué echa de menos | Ha necesitado ayuda para… |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

### Cuándo es estable

La versión es **estable** cuando:

- [ ] Arranca y se instala en todos los ordenadores de prueba (bloques A y C).
- [ ] No hay ningún fallo que haga perder datos o deje el ordenador sin arrancar.
- [ ] Funciona lo esencial: RIARS, IAQ-Gest, oficina, AutoFirma, Internet e impresión
      (E1–E3, F1–F2, F6, G1–G2, B12).
- [ ] Las personas de prueba pueden trabajar sin pedir ayuda para lo básico.
- [ ] Los fallos pequeños que quedan están apuntados en GitHub y ninguno es grave.
