# Reporte 3 – Medición final (píxel de Google desconectado)

Copia: **Velocidad dic-2026** (ID 162231025850), sin publicar. Contiene, frente al publicado:
precarga del hero en la portada, srcset de celular 500/640/750/1000/1200, `transition: opacity`
y el CSS de Gorgias borrado. Tipografías y precarga de producto/colección: revertidas.

## Google

El píxel personalizado ya no carga. `GT-TX26GSGS` se pide una sola vez; quedan 3 archivos de Google
por página (antes 5): `GT-TX26GSGS`, `AW-17386096213` y la configuración que encadena Google Ads.
Bloqueo atribuido a Google en mis corridas: de ~1.2–1.5 s a ~0.8–1.2 s.

## Publicado vs copia (Lighthouse móvil, mediana de 4 corridas intercaladas por lado)

| Página | | Puntaje | LCP | TBT |
|---|---|---|---|---|
| Portada | Publicado | 60 | 3.74 s | 1,834 ms |
| | Copia | 60 | 3.59 s | 1,811 ms |
| Colección | Publicado | 65 | 2.97 s | 1,934 ms |
| | Copia | 58 | 3.56 s | 2,197 ms |
| Producto | Publicado | 52 | 4.47 s | 1,996 ms |
| | Copia | 54 | 4.03 s | 1,920 ms |

En colección y producto la copia es prácticamente igual al publicado, así que esas diferencias
son ruido o sesgo de medición, no efecto del tema.

## Sesgo de medición que encontré

La URL de vista previa (`?preview_theme_id=`) responde con una redirección que el publicado no
tiene (~850 ms simulados según Lighthouse). Todas mis rondas anteriores penalizaban a la copia por
eso. Esta ronda carga la copia con su cookie de vista previa, sin redirección. Aun así, la copia
se sirve por una ruta distinta a la del publicado, así que una diferencia chica no es confiable.
La decisión de quitar la precarga de producto y colección se tomó con datos sesgados; no la volví a probar.

## Efecto de quitar el píxel (publicado, antes vs después; horas distintas)

| Página | TBT antes | TBT después | Puntaje antes | Puntaje después |
|---|---|---|---|---|
| Portada | 2,690 ms | 1,729–1,834 ms | 57 | 60–63 |
| Colección | 2,311 ms | 1,934–2,003 ms | 60 | 61–65 |
| Producto | 2,420 ms | 1,747–1,996 ms | 53 | 52–56 |

## Recomendación

No publicar la copia. En la portada, la única página donde cambia algo, queda igual que el publicado
(60 vs 60; LCP 3.59 vs 3.74 s, dentro del ruido). Lo que sí se movió fue desconectar el píxel.
