#!/usr/bin/env bash
# Revisa las uniones entre clips: guarda los 2 últimos fotogramas de cada clip y los 2 primeros del siguiente,
# y mide el parecido (SSIM) entre el último fotograma de N y el primero de N+1 (deben ser casi idénticos: > 0.95).
# Uso: revisar_uniones.sh carpeta_salida clip1.mp4 clip2.mp4 clip3.mp4 clip4.mp4 clip5.mp4
set -euo pipefail
out="$1"; shift; mkdir -p "$out"
clips=("$@")
for ((i=0; i<${#clips[@]}-1; i++)); do
  a="${clips[$i]}"; b="${clips[$((i+1))]}"; k=$((i+1))
  n=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$a")
  ffmpeg -v error -y -i "$a" -vf "select=gte(n\,$((n-2)))" -vsync 0 "$out/union${k}_A_%d.png"
  ffmpeg -v error -y -i "$b" -vf "select=lt(n\,2)" -vsync 0 "$out/union${k}_B_%d.png"
  ssim=$(ffmpeg -v info -i "$out/union${k}_A_2.png" -i "$out/union${k}_B_1.png" -lavfi "[0:v][1:v]scale2ref[a][b];[a][b]ssim" -f null - 2>&1 | grep -o 'All:[0-9.]*' | tail -1)
  ffmpeg -v error -y -i "$out/union${k}_A_1.png" -i "$out/union${k}_A_2.png" -i "$out/union${k}_B_1.png" -i "$out/union${k}_B_2.png" \
    -filter_complex "[0][1][2][3]hstack=inputs=4,scale=3840:-1" "$out/union${k}_tira.jpg"
  echo "Unión $k→$((k+1)): SSIM $ssim  (tira: $out/union${k}_tira.jpg)"
done
