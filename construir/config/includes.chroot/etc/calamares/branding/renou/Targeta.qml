/* Tarjeta crema con título y subtítulo, como en las muestras de grafica/final/muestras. */
import QtQuick 2.0;

Rectangle {
    property string titol: ""
    property string subtitol: ""
    x: parent.width * 0.03; y: parent.height * 0.05
    width: Math.max(t.width, s.width) + 48
    height: t.height + s.height + 40
    radius: 16
    color: "#EEF7F4EC"
    Text {
        id: t
        x: 24; y: 16
        text: parent.titol
        font.family: "Unbounded"; font.weight: Font.ExtraBold
        font.pixelSize: Math.max(18, parent.parent.height * 0.06)
        color: "#161616"
    }
    Text {
        id: s
        x: 24; anchors.top: t.bottom; anchors.topMargin: 6
        text: parent.subtitol
        font.family: "DM Sans"
        font.pixelSize: Math.max(12, parent.parent.height * 0.032)
        color: "#3B3A36"
    }
}
