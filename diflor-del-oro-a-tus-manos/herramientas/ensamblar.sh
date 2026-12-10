#!/usr/bin/env bash
# Une los cinco clips en una sola toma: 1920x1080, 24 fps, sin audio, sin disolvencias.
# Quita el primer fotograma de los clips 2 a 5 (repite el último del anterior y se ve como una pausa).
# Si se indica un logotipo PNG con transparencia, lo añade en posproducción sobre los últimos segundos.
# La posición del logotipo se puede cambiar con la variable LOGO_POS (por defecto centrado abajo);
# colócalo siempre sobre una zona clara y despejada del último plano.
# Uso: ensamblar.sh salida.mp4 clip1.mp4 clip2.mp4 clip3.mp4 clip4.mp4 clip5.mp4 [logo.png [segundos_logo]]
set -euo pipefail
out="$1"; shift
clips=("$1" "$2" "$3" "$4" "$5"); logo="${6:-}"; seg="${7:-2.5}"
tmp=$(mktemp -d); lista="$tmp/lista.txt"; : > "$lista"
for i in 0 1 2 3 4; do
  f="scale=1920:1080:flags=lanczos,fps=24,setsar=1"
  [ "$i" -gt 0 ] && f="$f,trim=start_frame=1,setpts=PTS-STARTPTS"
  ffmpeg -v error -y -i "${clips[$i]}" -an -vf "$f" -c:v libx264 -crf 12 -preset slow -pix_fmt yuv420p "$tmp/p$i.mp4"
  echo "file '$tmp/p$i.mp4'" >> "$lista"
done
ffmpeg -v error -y -f concat -safe 0 -i "$lista" -c copy "$tmp/union.mp4"
if [ -n "$logo" ]; then
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$tmp/union.mp4")
  ini=$(python3 -c "print(max(0, $dur - $seg))")
  # logotipo oficial, centrado en el tercio inferior, con entrada suave de 0.8 s
  ffmpeg -v error -y -i "$tmp/union.mp4" -loop 1 -i "$logo" -filter_complex \
    "[1:v]scale=520:-1,format=rgba,fade=t=in:st=$ini:d=0.8:alpha=1[l];[0:v][l]overlay=${LOGO_POS:-(W-w)/2:H-h-70}:enable='gte(t,$ini)':shortest=1" \
    -an -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -movflags +faststart "$out"
else
  ffmpeg -v error -y -i "$tmp/union.mp4" -an -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -movflags +faststart "$out"
fi
rm -rf "$tmp"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames:format=duration -of default=nw=1 "$out"
