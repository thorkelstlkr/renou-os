#!/bin/sh
# Construye la ISO de Renou OS dentro de un contenedor Debian 13 con privilegios.
# Uso: construir/construir.sh            (en el servidor o en GitHub Actions)
# Resultado: construir/obra/renou-os-1.0-talaiot-amd64.hybrid.iso
set -e
cd "$(dirname "$0")"
DOCKER="${DOCKER:-docker}"
$DOCKER run --rm --privileged --dns 1.1.1.1 \
    -v "$(cd .. && pwd)":/renou -w /renou/construir \
    -e PROPIETARI="$(id -u):$(id -g)" \
    debian:trixie sh -c '
set -e
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq live-build python3-pil curl ca-certificates >/dev/null
# Se conserva obra/cache (paquetes ya descargados) para que la siguiente vez vaya más rápido
mkdir -p obra && find obra -mindepth 1 -maxdepth 1 ! -name cache -exec rm -rf {} +
cp -a auto config obra/
python3 grafics.py ../grafica obra/config
mkdir -p obra/config/includes.chroot/var/cache/renou-debs
grep -v "^#" propis.txt | grep . | while read url huella; do
    f="obra/config/includes.chroot/var/cache/renou-debs/$(basename "$url")"
    curl -fsSL --retry 3 -o "$f" "$url"
    echo "$huella  $f" | sha256sum -c --quiet || { echo "Huella incorrecta: $url"; exit 1; }
done
cd obra
lb config
lb build
chown -R "$PROPIETARI" /renou/construir/obra 2>/dev/null || true
ls -la *.iso
'
