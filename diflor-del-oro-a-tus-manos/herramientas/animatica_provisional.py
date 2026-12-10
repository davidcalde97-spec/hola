"""Animática provisional de «Del oro a tus manos» (Diflor).

NO es la película: son fotogramas procedurales (formas, luz y color) que marcan
el ritmo de las cinco escenas para poder probar la landing antes de generar los
clips. El anillo que aparece es la foto real de la ficha (recorte de frente) y
la mano es una foto real de la galería del producto. No interviene ninguna IA.

Uso: python3 animatica_provisional.py <carpeta_proyecto> [fps]
Salida: <proyecto>/landing/frames/f_0001.webp ... (1280x720)
"""
import os
import sys
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

P = sys.argv[1]
FPS = int(sys.argv[2]) if len(sys.argv) > 2 else 6
W, H = 1280, 720
DUR = 32.0
rng = np.random.default_rng(78312)

ORO = np.array([0.93, 0.70, 0.22])
NARANJA = np.array([1.00, 0.46, 0.06])
AMARILLO = np.array([1.00, 0.86, 0.52])
MARFIL = np.array([246, 241, 231]) / 255.0
AZUL = np.array([37, 52, 108]) / 255.0          # #25346C, azul marino Diflor


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


def fbm(h, w, base=6, octavas=5, seed=0):
    r = np.random.default_rng(seed)
    out = np.zeros((h, w))
    amp, tot = 1.0, 0.0
    for o in range(octavas):
        n = base * 2 ** o
        g = r.random((max(2, int(n * h / w) + 2), n + 2))
        z = ndi.zoom(g, (h / (g.shape[0] - 1), w / (g.shape[1] - 1)), order=1)[:h, :w]
        out += amp * z
        tot += amp
        amp *= 0.5
    return out / tot


def a_img(arr):
    return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), 'RGB')


def de_img(img):
    return np.asarray(img.convert('RGB')).astype(np.float64) / 255.0


YY, XX = np.mgrid[0:H, 0:W].astype(np.float64)


def halo(cx, cy, r):
    return np.exp(-(((XX - cx) ** 2 + (YY - cy) ** 2) / (2 * r * r)))


# ---------- Escena 1: la veta ----------
BW, BH = 2200, 1240
_n1 = fbm(BH, BW, 5, 6, 1)
_n2 = fbm(BH, BW, 40, 3, 2)
_by, _bx = np.mgrid[0:BH, 0:BW].astype(np.float64)
roca = (0.03 + 0.20 * _n1 ** 2.2 + 0.05 * _n2)[..., None] * np.array([1.0, 0.93, 0.86])
# veta diagonal: de abajo a la derecha hacia arriba a la izquierda
x1, y1, x2, y2 = 0.95 * BW, 0.92 * BH, 0.28 * BW, 0.10 * BH
dx, dy = x2 - x1, y2 - y1
L = math.hypot(dx, dy)
dist = ((_bx - x1) * dy - (_by - y1) * dx) / L + 90 * (fbm(BH, BW, 7, 4, 3) - 0.5)
ancho = 26 + 60 * fbm(BH, BW, 9, 3, 4)
veta = ss(0, 1, (ancho - np.abs(dist)) / 14) * ss(0.25, 0.6, _n2 + 0.35 * fbm(BH, BW, 18, 2, 5))
rayo = np.exp(-(((_bx - 0.60 * BW) + 0.35 * (_by - 0.5 * BH)) / (0.13 * BW)) ** 2) * ss(BH, 0, _by) ** 0.4
luz = 0.25 + 1.6 * rayo
sombra_izq = 0.25 + 0.75 * ss(0.15 * BW, 0.55 * BW, _bx)
roca = roca * luz[..., None] * sombra_izq[..., None]
brillo = (0.35 + 0.9 * fbm(BH, BW, 60, 3, 6)) * (0.5 + 1.2 * rayo) * sombra_izq
roca = roca * (1 - veta[..., None]) + veta[..., None] * ORO * brillo[..., None]
roca += (rayo * 0.10)[..., None] * AMARILLO
ROCA = a_img(roca)


def pepita_sprite(tam=220):
    yy, xx = np.mgrid[0:tam, 0:tam].astype(np.float64)
    ang = np.arctan2(yy - tam / 2, xx - tam / 2)
    rad = np.hypot(xx - tam / 2, yy - tam / 2)
    borde = tam * (0.33 + 0.05 * np.sin(3 * ang + 1) + 0.035 * np.sin(7 * ang) + 0.02 * np.sin(11 * ang + 2))
    alfa = ss(1.5, -1.5, rad - borde)
    tex = 0.35 + 0.9 * fbm(tam, tam, 6, 4, 7) + 0.35 * ss(tam * 0.5, 0, yy)
    rgb = np.clip(ORO * tex[..., None], 0, 1)
    return Image.fromarray((np.dstack([rgb, alfa]) * 255).astype(np.uint8), 'RGBA')


PEPITA = pepita_sprite()


def pegar(base, sprite, cx, cy, tam, giro=0.0, opacidad=1.0):
    s = sprite.rotate(giro, resample=Image.BICUBIC, expand=False)
    esc = tam / sprite.width
    s = s.resize((max(2, int(sprite.width * esc)), max(2, int(sprite.height * esc))), Image.LANCZOS)
    if opacidad < 1:
        s.putalpha(s.getchannel('A').point(lambda v: int(v * opacidad)))
    base.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)


def escena1(t):
    k = ss(0, 3.2, t)
    zoom = lerp(1.0, 1.75, k)
    cx, cy = lerp(0.52, 0.60, k) * BW, lerp(0.50, 0.50, k) * BH
    vw, vh = BW / (1.72 * zoom), BH / (1.72 * zoom)
    caja = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
    img = ROCA.resize((W, H), Image.BICUBIC, box=caja)
    if t >= 3.0:
        caida = ss(4.5, 6.0, t)
        arr = de_img(img)
        d = int(caida * 1.15 * H)
        if d > 0:
            nuevo = np.zeros_like(arr)
            if d < H:
                nuevo[:H - d] = arr[d:]
            arr = nuevo
        arr += (halo(W / 2, H + 60, 260) * 0.9 * caida)[..., None] * NARANJA
        img = a_img(arr)
        suelta = ss(3.0, 4.5, t)
        py = lerp(H * 0.47, H * 0.5, suelta)
        pegar(img, PEPITA, W / 2 + 8 * (1 - suelta), py, lerp(150, 190, suelta), giro=60 * suelta + 40 * caida)
    return img


# ---------- Escena 2: la caída al crisol ----------
RAD = np.hypot(XX - W / 2, YY - H / 2)
ANG = np.arctan2(YY - H / 2, XX - W / 2)
_tunel = fbm(512, 1024, 8, 5, 11)


def remolino(t, radio, cx=W / 2, cy=H / 2, ry=1.0):
    x, y = XX - cx, (YY - cy) / ry
    r = np.hypot(x, y)
    a = np.arctan2(y, x)
    v = 0.5 + 0.5 * np.sin(3 * a + 7 * np.log(r / max(radio, 1) + 0.08) - 1.6 * t)
    v = 0.55 * v + 0.45 * (0.5 + 0.5 * np.sin(5 * a - 11 * np.log(r / max(radio, 1) + 0.05) + 0.9 * t))
    col = NARANJA * (1 - v[..., None]) + AMARILLO * v[..., None]
    col = col * (0.75 + 0.35 * ss(radio, 0, r))[..., None]
    masa = ss(1.5, -1.5, r - radio)
    return col, masa, r


def escena2(t):
    u = t - 6.0
    # paredes del tiro: textura polar que se acerca
    lr = np.log(RAD / 40 + 1) * 160 + u * 170
    ty = np.abs((lr % 1022) - 511).astype(int)          # onda triangular: sin costura
    tx = ((np.abs(ANG) / math.pi) * 1023).astype(int)   # espejo: sin costura
    pared = _tunel[ty, tx] ** 2.0
    prox = ss(60, 520, RAD)
    apertura = ss(2.0, 3.5, u)                     # el tiro se abre sobre el taller
    arr = (pared * prox * 0.33 * (1 - 0.85 * apertura))[..., None] * np.array([1.0, 0.62, 0.34])
    radio = lerp(26, 120, ss(0, 2.0, u))
    radio = lerp(radio, 250, ss(2.0, 3.5, u))
    radio = lerp(radio, 305, ss(4.5, 6.0, u))
    col, masa, r = remolino(t, radio)
    def_disco = ss(1.2, 3.2, u)                    # de resplandor difuso a crisol definido
    resplandor = np.exp(-(r / (radio * 1.9)) ** 2) * lerp(1.0, 0.35, def_disco)
    arr += resplandor[..., None] * NARANJA
    aro = ss(radio * 1.16, radio * 1.02, r) * ss(radio * 0.98, radio * 1.03, r) * def_disco
    arr = arr * (1 - 0.9 * aro[..., None]) + aro[..., None] * np.array([0.05, 0.035, 0.03])
    m = (masa * def_disco)[..., None]
    arr = arr * (1 - m) + col * m
    if 3.4 <= u <= 5.2:                            # salpicadura y ondas
        s = (u - 3.4) / 1.8
        onda = np.exp(-((r - s * radio) / 9) ** 2) * (1 - s) * masa
        arr += onda[..., None] * AMARILLO * 0.9
    img = a_img(arr)
    if u < 3.6:
        tam = lerp(190, 46, ss(0, 3.5, u))
        pegar(img, PEPITA, W / 2, H / 2, tam, giro=100 + 150 * u, opacidad=1 - ss(3.3, 3.6, u))
    return img


# ---------- Escena 3: el vertido ----------
_taller = fbm(H, W, 4, 5, 21)
CANTERA = np.array([0.80, 0.74, 0.66])


def fondo_taller(calor=1.0):
    arr = (0.015 + 0.05 * _taller)[..., None] * np.array([0.75, 0.85, 1.15])
    return arr * calor


def bloque(d, cx, cy, rx, ry, alto, glow):
    # bloque de cantera clara con canal en forma de aro en la cara superior
    cuerpo = [(cx - rx * 1.45, cy), (cx + rx * 1.45, cy), (cx + rx * 1.32, cy + alto), (cx - rx * 1.32, cy + alto)]
    c = tuple(int(v * 255 * (0.42 + 0.3 * glow)) for v in CANTERA)
    d.polygon(cuerpo, fill=c)
    tapa = tuple(int(v * 255 * (0.62 + 0.3 * glow)) for v in CANTERA)
    d.ellipse((cx - rx * 1.45, cy - ry * 1.5, cx + rx * 1.45, cy + ry * 1.5), fill=tapa)


def escena3(t):
    u = t - 12.0
    sube = ss(0, 2.0, u)
    gira = ss(2.0, 4.0, u)
    entra = ss(4.0, 6.0, u)
    radio = lerp(305, 120, sube)
    ry = lerp(1.0, 0.30, gira)
    ccx = lerp(lerp(W / 2, 400, gira), 300, entra)
    ccy = lerp(lerp(H / 2, 250, gira), 120, entra)
    radio = lerp(radio, 150, entra)
    arr = fondo_taller(lerp(0.3, 1.0, sube))
    capa = Image.new('RGB', (W, H), (0, 0, 0))
    d = ImageDraw.Draw(capa)
    # banco de trabajo
    by = lerp(H + 40, 560, gira)
    by = lerp(by, 640, entra)
    if by < H:
        d.rectangle((0, by, W, H), fill=(16, 18, 26))
    # bloque de cantera
    bx, bcy = lerp(820, 640, entra), lerp(560, 470, entra) + (1 - gira) * 400
    brx, bry = lerp(110, 210, entra), lerp(22, 42, entra)
    bloque(d, bx, bcy, brx, bry, lerp(90, 260, entra), 0.4 * entra)
    # cuerpo del crisol (visto de lado) y su cuna
    if gira > 0.02:
        g = int(255 * 0.10 * gira)
        d.polygon([(ccx - radio, ccy), (ccx + radio, ccy), (ccx + radio * 0.72, ccy + radio * 1.25 * gira),
                   (ccx - radio * 0.72, ccy + radio * 1.25 * gira)], fill=(g + 10, g + 8, g + 8))
    arr += de_img(capa.filter(ImageFilter.GaussianBlur(1.2)))
    col, masa, r = remolino(t, radio, ccx, ccy, ry)
    arr += (np.exp(-(r / (radio * 1.7)) ** 2) * 0.5)[..., None] * NARANJA
    aro = ss(radio * 1.14, radio * 1.02, r) * ss(radio * 0.98, radio * 1.03, r)
    arr = arr * (1 - 0.9 * aro[..., None]) + aro[..., None] * np.array([0.05, 0.035, 0.03])
    arr = arr * (1 - masa[..., None]) + col * masa[..., None]
    if u > 3.6:                                    # chorro y canal encendido
        f = ss(3.6, 4.6, u)
        luzc = Image.new('L', (W, H), 0)
        dl = ImageDraw.Draw(luzc)
        x0, y0 = ccx + radio * 0.95, ccy + 6
        pts = []
        for i in range(41):
            s = i / 40 * f
            px = lerp(x0, bx, s) + 40 * math.sin(s * math.pi) * (1 - s)
            py = lerp(y0, bcy, s ** 1.6)
            pts.append((px, py))
        dl.line(pts, fill=255, width=int(lerp(7, 11, entra)), joint='curve')
        if f > 0.95:
            lleno = ss(4.6, 6.0, u)
            dl.ellipse((bx - brx, bcy - bry, bx + brx, bcy + bry), outline=255, width=int(lerp(6, 14, lleno)))
        nucleo = np.asarray(luzc.filter(ImageFilter.GaussianBlur(2))).astype(np.float64) / 255
        aura = np.asarray(luzc.filter(ImageFilter.GaussianBlur(22))).astype(np.float64) / 255
        arr += aura[..., None] * NARANJA * 1.6 + nucleo[..., None] * AMARILLO
    return a_img(arr)


# ---------- Escenas 4 y 5: el anillo real ----------
ANILLO = Image.open(os.path.join(P, 'referencias-anillo', 'recortes', '78312ML_frente_recorte.png')).convert('RGBA')
MANO = Image.open(os.path.join(P, 'referencias-anillo', 'originales', '78312ML_en-mano-A.jpg')).convert('RGB')
_vapor = fbm(H, W, 5, 5, 31)
_bokeh = ndi.gaussian_filter(fbm(H, W, 3, 3, 32), 30)


def marfil(t):
    v = 0.94 + 0.10 * (_bokeh - 0.5) + 0.05 * ss(H, 0, YY)
    return np.clip(MARFIL * v[..., None], 0, 1)


def anillo_tintado(calor):
    a = np.asarray(ANILLO).astype(np.float64) / 255
    rgb = a[..., :3]
    caliente = np.clip(rgb.mean(axis=2, keepdims=True) * 1.25, 0, 1) * (NARANJA * 0.6 + AMARILLO * 0.4)
    rgb = rgb * (1 - calor) + caliente * calor
    return Image.fromarray((np.dstack([rgb, a[..., 3]]) * 255).astype(np.uint8), 'RGBA')


def escena4(t):
    u = t - 18.0
    bx, bcy, brx, bry = 640, 470, 210, 42
    claro = ss(3.0, 5.0, u)
    arr = fondo_taller()
    capa = Image.new('RGB', (W, H), (0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.rectangle((0, 640, W, H), fill=(16, 18, 26))
    bloque(d, bx, bcy, brx, bry, 260, 0.4)
    arr += de_img(capa.filter(ImageFilter.GaussianBlur(1.2)))
    luzc = Image.new('L', (W, H), 0)
    dl = ImageDraw.Draw(luzc)
    chorro = 1 - ss(0, 1.5, u)
    if chorro > 0.02:
        pts = [(lerp(442, bx, i / 30) + 40 * math.sin(i / 30 * math.pi) * (1 - i / 30), lerp(126, bcy, (i / 30) ** 1.6))
               for i in range(31)]
        dl.line(pts, fill=int(255 * chorro), width=max(2, int(11 * chorro)), joint='curve')
    dl.ellipse((bx - brx, bcy - bry, bx + brx, bcy + bry), fill=255)
    nucleo = np.asarray(luzc.filter(ImageFilter.GaussianBlur(2))).astype(np.float64) / 255
    aura = np.asarray(luzc.filter(ImageFilter.GaussianBlur(26))).astype(np.float64) / 255
    arr += aura[..., None] * NARANJA * 1.5 + nucleo[..., None] * (AMARILLO * 0.9 + 0.1)
    # vapor y paso a la luz marfil
    vap = ss(0.42, 0.75, _vapor + 0.25 * np.sin(u + XX / 300)) * ss(2.0, 4.0, u) * ss(H, 150, YY)
    arr = arr * (1 - 0.8 * vap[..., None]) + 0.8 * vap[..., None] * MARFIL
    arr = arr * (1 - claro) + marfil(t) * claro
    img = a_img(arr)
    if u > 1.5:
        sube = ss(1.5, 4.6, u)
        alto = lerp(250, 300, sube)
        cy = lerp(bcy + 20, H * 0.44, sube)
        an = anillo_tintado(1 - ss(2.6, 4.4, u))
        esc = alto / an.height
        an = an.resize((int(an.width * esc), int(alto)), Image.LANCZOS)
        x0, y0 = int(bx - an.width / 2), int(cy - an.height / 2)
        # lo que aun no emerge queda oculto bajo la superficie del metal
        corte = int(lerp(bcy, H + 10, ss(2.2, 3.6, u)))
        visible = max(0, min(an.height, corte - y0))
        if visible > 2:
            rec = an.crop((0, 0, an.width, visible))
            img.paste(rec, (x0, y0), rec)
    return img


def tarjeta_mano(tam):
    m = MANO.crop((140, 140, 940, 940)).resize((tam, tam), Image.LANCZOS)
    masc = Image.new('L', (tam, tam), 0)
    ImageDraw.Draw(masc).rounded_rectangle((0, 0, tam - 1, tam - 1), radius=18, fill=255)
    m.putalpha(masc)
    return m


TARJETA = tarjeta_mano(420)


def escena5(t):
    u = t - 24.0
    arr = marfil(t)
    # acento textil azul marino Diflor que entra por abajo
    tela = ss(0, 2.5, u)
    borde = H - 105 * tela + 18 * np.sin(XX / 170 + 0.6) + 10 * np.sin(XX / 61)
    m = ss(-2, 2, YY - borde)
    pliegue = 0.80 + 0.20 * np.sin(XX / 95 + YY / 40)
    arr = arr * (1 - m[..., None]) + (AZUL * pliegue[..., None]) * m[..., None]
    img = a_img(arr)
    mov = ss(2.0, 5.0, u)
    alto = lerp(300, 250, ss(0, 5.0, u))
    cx = lerp(W / 2, 720, mov)
    cy = lerp(H * 0.44, 300, mov) + 4 * math.sin(u * 0.9) * mov
    if mov > 0.02:
        tx = lerp(W + 240, 1030, ss(2.2, 5.0, u))
        som = Image.new('L', (W, H), 0)
        ImageDraw.Draw(som).rounded_rectangle((tx - 210, 300 - 200, tx + 210, 300 + 226), radius=18, fill=90)
        som = som.filter(ImageFilter.GaussianBlur(22))
        img.paste(Image.new('RGB', (W, H), (60, 50, 40)), (0, 0), som)
        img.paste(TARJETA, (int(tx - 210), 300 - 210), TARJETA)
    an = ANILLO
    esc = alto / an.height
    an = an.resize((int(an.width * esc), int(alto)), Image.LANCZOS)
    img.paste(an, (int(cx - an.width / 2), int(cy - an.height / 2)), an)
    return img


def cuadro(t):
    if t < 6:
        return escena1(t)
    if t < 12:
        return escena2(t)
    if t < 18:
        return escena3(t)
    if t < 24:
        return escena4(t)
    return escena5(t)


if __name__ == '__main__':
    salida = os.path.join(P, 'landing', 'frames')
    os.makedirs(salida, exist_ok=True)
    n = int(DUR * FPS)
    for i in range(n):
        t = i / FPS
        cuadro(t).save(os.path.join(salida, f'f_{i + 1:04d}.webp'), quality=72, method=4)
    print('fotogramas:', n)
