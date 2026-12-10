"""Compone el anillo REAL (recorte de la foto de la ficha) sobre un fotograma, sin regenerarlo con IA.
Sirve para los planos finales si el modelo alteró la joya: revelación (frente) y cierre.

Uso: python3 componer_anillo.py fondo.png recorte.png salida.png --x 960 --y 470 --alto 420 [--giro 0] [--calidez 0.0] [--sombra 0.25]
  x, y: centro del anillo en el fotograma; alto: altura del anillo en pixeles.
  calidez: 0 a 1, tiñe ligeramente el recorte hacia la luz cálida del plano para que asiente.
"""
import argparse
import numpy as np
from PIL import Image, ImageFilter

a = argparse.ArgumentParser()
a.add_argument('fondo'); a.add_argument('recorte'); a.add_argument('salida')
a.add_argument('--x', type=float, required=True); a.add_argument('--y', type=float, required=True)
a.add_argument('--alto', type=float, required=True); a.add_argument('--giro', type=float, default=0)
a.add_argument('--calidez', type=float, default=0.0); a.add_argument('--sombra', type=float, default=0.25)
o = a.parse_args()

fondo = Image.open(o.fondo).convert('RGB')
an = Image.open(o.recorte).convert('RGBA')
if o.giro:
    an = an.rotate(o.giro, resample=Image.BICUBIC, expand=True)
esc = o.alto / an.height
an = an.resize((max(1, round(an.width * esc)), max(1, round(o.alto))), Image.LANCZOS)
if o.calidez > 0:
    px = np.asarray(an).astype(np.float64)
    px[..., :3] *= 1 - o.calidez * np.array([0.0, 0.05, 0.14])
    an = Image.fromarray(np.clip(px, 0, 255).astype(np.uint8), 'RGBA')
x0, y0 = round(o.x - an.width / 2), round(o.y - an.height / 2)
if o.sombra > 0:
    som = Image.new('L', fondo.size, 0)
    som.paste(an.getchannel('A').point(lambda v: int(v * o.sombra)), (x0 + round(o.alto * .02), y0 + round(o.alto * .03)))
    som = som.filter(ImageFilter.GaussianBlur(max(2, o.alto * .03)))
    fondo.paste(Image.new('RGB', fondo.size, (60, 45, 30)), (0, 0), som)
fondo.paste(an, (x0, y0), an)
fondo.save(o.salida)
print('guardado', o.salida)
