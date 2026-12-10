"""Prepara recortes con transparencia del anillo real y del logotipo oficial.
No redibuja nada: solo convierte el fondo blanco en transparencia.
Uso: python3 preparar_recursos.py <carpeta_proyecto>
"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

P = sys.argv[1]

def recorte_fondo_blanco(src, dst, umbral=247, max_lado=1600, sombra_desde=None):
    """sombra_desde: fraccion de la altura a partir de la cual tambien se retira
    la sombra gris clara de estudio (solo si toca el fondo). Nunca se usa sobre la piedra."""
    im = Image.open(src).convert('RGB')
    a = np.asarray(im).astype(np.int16)
    h, w = a.shape[:2]
    mn, mx = a.min(axis=2), a.max(axis=2)
    blanco = (mn >= umbral)
    if sombra_desde is not None:
        y0 = int(h * sombra_desde)
        gris = (mn >= 200) & ((mx - mn) <= 10)
        gris[:y0] = False
        blanco = blanco | gris
    etiquetas, n = ndi.label(blanco)
    fondo = np.zeros_like(blanco)
    borde = set(np.unique(np.concatenate([etiquetas[0], etiquetas[-1], etiquetas[:, 0], etiquetas[:, -1]])))
    borde.discard(0)
    idx = np.arange(1, n + 1)
    tam = ndi.sum(blanco, etiquetas, index=idx)
    minimo = ndi.minimum(mn, etiquetas, index=idx)
    for i in idx:
        grande = tam[i - 1] > 0.012 * h * w                       # interior del aro
        hueco_puro = tam[i - 1] > 0.0006 * h * w and minimo[i - 1] >= 253   # huecos del engaste
        if i in borde or grande or hueco_puro:
            fondo |= (etiquetas == i)
    alfa = Image.fromarray(((~fondo) * 255).astype(np.uint8))
    alfa = alfa.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    out = im.convert('RGBA'); out.putalpha(alfa)
    caja = alfa.point(lambda v: 255 if v > 8 else 0).getbbox()
    m = 24
    caja = (max(caja[0]-m, 0), max(caja[1]-m, 0), min(caja[2]+m, w), min(caja[3]+m, h))
    out = out.crop(caja)
    if max(out.size) > max_lado:
        out.thumbnail((max_lado, max_lado), Image.LANCZOS)
    out.save(dst)
    return out.size

def logo_a_png(src, dst, ancho=1600):
    im = Image.open(src).convert('RGB')
    im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255.0
    alfa = 1.0 - a.min(axis=2)                 # blanco -> transparente
    alfa = np.clip(alfa * 1.35, 0, 1)
    seguro = np.maximum(alfa, 1e-3)[..., None]
    rgb = np.clip((a - (1 - alfa[..., None])) / seguro, 0, 1)
    out = np.dstack([rgb, alfa[..., None]])
    Image.fromarray((out * 255).round().astype(np.uint8), 'RGBA').save(dst)

ref = os.path.join(P, 'referencias-anillo')
for n, sombra in [('frente', 0.55), ('perfil', 0.55), ('tres-cuartos', 0.60), ('superior', None)]:
    s = recorte_fondo_blanco(os.path.join(ref, 'originales', f'78312ML_{n}.jpg'),
                             os.path.join(ref, 'recortes', f'78312ML_{n}_recorte.png'), sombra_desde=sombra)
    print(n, s)
logo_a_png(os.path.join(P, 'marca', 'Logotipo-Diflor-WEB-03_original-3300x1772.jpg'),
           os.path.join(P, 'marca', 'Logotipo-Diflor_transparente-1600.png'))
print('logo ok')
