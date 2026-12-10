#!/usr/bin/env bash
# Extrae el ÚLTIMO fotograma exacto de un clip, sin pérdida, para usarlo como start_image del siguiente.
# Uso: ultimo_fotograma.sh clip1.mp4 clip2_inicio.png
set -euo pipefail
n=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$1")
ffmpeg -v error -y -i "$1" -vf "select=eq(n\,$((n-1)))" -vsync 0 -frames:v 1 "$2"
echo "$1: $n fotogramas; último guardado en $2"
