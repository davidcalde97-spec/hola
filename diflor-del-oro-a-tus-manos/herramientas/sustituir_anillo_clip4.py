"""Sustituye el anillo generado por la IA por el recorte de la foto REAL en la cola del clip 4.

El anillo queda quieto sobre fondo marfil en los últimos fotogramas; ahí se borra el anillo generado
(fondo reconstruido con un ajuste polinómico + grano), se coloca el recorte real en la misma posición
y el cambio se cubre con un destello local sobre la piedra (no es disolvencia de cuadro completo).

Uso: python3 sustituir_anillo_clip4.py dir_fotogramas recorte.png dir_salida
  dir_fotogramas: PNG numerados NNN.png (110..153) del clip 4 a 1920x1080.
"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter

ent, recorte, sal = sys.argv[1:4]
os.makedirs(sal, exist_ok=True)
INI, FIN = 134, 153            # fotogramas que se tocan
T0, T1 = 137, 145              # rampa del cambio
CAJA = (693, 222, 1231, 863)   # caja del anillo generado, ya quieto
ALTO = 641; CX, CY = 962, 542
PIEDRA = (962, 285)
rng = np.random.default_rng(7)

an = Image.open(recorte).convert('RGBA')
esc = ALTO / an.height
an = an.resize((round(an.width * esc), ALTO), Image.LANCZOS)
px = np.asarray(an).astype(np.float64)
px[..., :3] *= 1 - 0.22 * np.array([0.0, 0.05, 0.14])   # asienta en la luz cálida del plano
an = Image.fromarray(np.clip(px, 0, 255).astype(np.uint8), 'RGBA')

H, W = 1080, 1920
yy, xx = np.mgrid[0:H, 0:W]
m = 70
dentro = (xx > CAJA[0]-m) & (xx < CAJA[2]+m) & (yy > CAJA[1]-m) & (yy < CAJA[3]+m)
masc = Image.fromarray((dentro*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(25))
masc_f = np.asarray(masc).astype(np.float64)[..., None] / 255
xn, yn = xx/W - .5, yy/H - .5
base = np.stack([np.ones_like(xn), xn, yn, xn*xn, xn*yn, yn*yn, xn**3, yn**3, xn*xn*yn, xn*yn*yn], -1)
fuera = ~((xx > CAJA[0]-m-40) & (xx < CAJA[2]+m+40) & (yy > CAJA[1]-m-40) & (yy < CAJA[3]+m+40))
sub = fuera & (xx % 6 == 0) & (yy % 6 == 0)
d2 = (xx-PIEDRA[0])**2 + (yy-PIEDRA[1])**2
halo = np.exp(-d2/(2*170.0**2))[..., None]*0.75 + np.exp(-d2/(2*45.0**2))[..., None]*0.6

for n in range(110, FIN+1):
    im = Image.open(f'{ent}/{n:03d}.png').convert('RGB')
    if n < INI:
        im.save(f'{sal}/{n:03d}.png'); continue
    a = np.asarray(im).astype(np.float64)
    limpio = a.copy()
    for c in range(3):
        coef, *_ = np.linalg.lstsq(base[sub], a[..., c][sub], rcond=None)
        limpio[..., c] = base @ coef
    # solo se reconstruye donde está el anillo generado (difiere del fondo liso), no toda la caja
    dif = np.abs(a - limpio).max(axis=2) * dentro
    mr = Image.fromarray(((dif > 14)*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(9))
    mr = np.asarray(mr).astype(np.float64)[..., None] / 255
    # corrige el nivel del ajuste con el borde real de la zona, y añade el grano del plano
    anillo_b = (mr[..., 0] > .02)
    borde = dentro & ~anillo_b
    limpio += (a[borde] - limpio[borde]).mean(axis=0)
    grano = rng.normal(0, 1.6, (H, W, 1))
    limpio = a*(1-mr) + (limpio+grano)*mr
    real = Image.fromarray(np.clip(limpio, 0, 255).astype(np.uint8))
    real.paste(an, (round(CX-an.width/2), round(CY-an.height/2)), an)
    real = np.asarray(real).astype(np.float64)
    t = np.clip((n-T0)/(T1-T0), 0, 1); t = t*t*(3-2*t)
    out = a*(1-t) + real*t
    brillo = np.sin(np.pi*np.clip((n-T0+1)/(T1-T0+2), 0, 1))**2
    out = out + (255-out)*halo*brillo
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(f'{sal}/{n:03d}.png')
print('listo')
