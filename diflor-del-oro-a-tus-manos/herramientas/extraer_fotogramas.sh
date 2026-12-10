#!/usr/bin/env bash
# Convierte la película final en los cuadros de la landing (solo los necesarios: 12 por segundo, 1280x720, WebP).
# Uso: extraer_fotogramas.sh pelicula.mp4 [cuadros_por_segundo=12]
set -euo pipefail
aqui="$(cd "$(dirname "$0")" && pwd)"; destino="$aqui/../landing/frames"; fps="${2:-12}"
mkdir -p "$destino"; rm -f "$destino"/f_*.webp
ffmpeg -v error -y -i "$1" -vf "fps=$fps,scale=1280:720:flags=lanczos" -c:v libwebp -quality 78 -compression_level 5 "$destino/f_%04d.webp"
n=$(ls "$destino"/f_*.webp | wc -l)
echo "Listo: $n cuadros en landing/frames ($(du -sh "$destino" | cut -f1))."
echo "En landing/index.html, dentro de PELICULA, pon:  total: $n,  provisional: false"
echo "y ajusta tonoClaroDesde y foco viendo en qué avance la imagen se vuelve clara y dónde queda el anillo."
