/* Diapositivas del instalador de Renou OS 1.0 Talaiot (generado; ver grafica/final/LEEME.md).
   Las imágenes no llevan texto: el título y el subtítulo se pintan aquí para poder traducirlos. */
import QtQuick 2.0;
import calamares.slideshow 1.0;

Presentation {
    id: presentation

    Timer {
        interval: 8000
        running: presentation.activatedInCalamares
        repeat: true
        onTriggered: presentation.goToNextSlide()
    }

    Slide {
        anchors.fill: parent
        Image { anchors.fill: parent; source: "diapositives/01-benvinguda.jpg"; fillMode: Image.PreserveAspectCrop; smooth: true }
        Targeta { titol: "Benvinguts a Renou OS"; subtitol: "El sistema lliure i gratuït per a les associacions de Mallorca." }
    }

    Slide {
        anchors.fill: parent
        Image { anchors.fill: parent; source: "diapositives/02-gestio.jpg"; fillMode: Image.PreserveAspectCrop; smooth: true }
        Targeta { titol: "Gestiona l'associació"; subtitol: "Socis, quotes, comptabilitat, subvencions i actes amb IAQ-Gest." }
    }

    Slide {
        anchors.fill: parent
        Image { anchors.fill: parent; source: "diapositives/03-radio.jpg"; fillMode: Image.PreserveAspectCrop; smooth: true }
        Targeta { titol: "Fes ràdio"; subtitol: "RIARS: programació, falques i emissió en directe per Internet." }
    }

    Slide {
        anchors.fill: parent
        Image { anchors.fill: parent; source: "diapositives/04-oficina.jpg"; fillMode: Image.PreserveAspectCrop; smooth: true }
        Targeta { titol: "Oficina i tràmits"; subtitol: "LibreOffice, AutoFirma i accés directe als tràmits del Govern i l'ATIB." }
    }

    Slide {
        anchors.fill: parent
        Image { anchors.fill: parent; source: "diapositives/05-disseny.jpg"; fillMode: Image.PreserveAspectCrop; smooth: true }
        Targeta { titol: "Disseny i xarxes"; subtitol: "Cartells, revistes i publicacions amb GIMP, Inkscape i Scribus." }
    }

    Slide {
        anchors.fill: parent
        Image { anchors.fill: parent; source: "diapositives/06-jocs.jpg"; fillMode: Image.PreserveAspectCrop; smooth: true }
        Targeta { titol: "Jocs amb sabor mallorquí"; subtitol: "Els jocs de renou.org/jocs, a un clic des del menú." }
    }

    Slide {
        anchors.fill: parent
        Image { anchors.fill: parent; source: "diapositives/07-copies.jpg"; fillMode: Image.PreserveAspectCrop; smooth: true }
        Targeta { titol: "Còpies i núvol"; subtitol: "Els teus documents segurs: còpies automàtiques, Syncthing i Google Drive." }
    }

    Slide {
        anchors.fill: parent
        Image { anchors.fill: parent; source: "diapositives/08-comunitat.jpg"; fillMode: Image.PreserveAspectCrop; smooth: true }
        Targeta { titol: "Comunitat Renou"; subtitol: "L'agenda, l'ocupació i la xarxa d'entitats de Mallorca, sempre a mà." }
    }

    function onActivate() { presentation.currentSlide = 0; }
    function onLeave() { }
}
