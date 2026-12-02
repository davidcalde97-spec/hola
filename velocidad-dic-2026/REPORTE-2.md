# Reporte 2 – Velocidad dic-2026 (después de quitar apps)

Copia: **Velocidad dic-2026** (ID 162231025850), sin publicar.
Vista previa: https://imperialjewelry.com.mx/?preview_theme_id=162231025850

## Mediciones (Lighthouse móvil, mediana, corridas intercaladas)

Publicado actual (sin Gorgias, con Klaviyo) contra la copia, misma hora. Portada 4 corridas por lado; colección y producto 3.

| Página | | Puntaje | LCP | TBT |
|---|---|---|---|---|
| Portada | Publicado | 57 | 3.75 s | 2,690 ms |
| | Copia | 57 | 3.60 s | 2,740 ms |
| Colección | Publicado | 60 | 3.32 s | 2,311 ms |
| | Copia | 57 | 3.49 s | 2,424 ms |
| Producto | Publicado | 53 | 3.81 s | 2,420 ms |
| | Copia | 52 | 3.75 s | 2,886 ms |

Referencia de ayer, publicado con Gorgias: portada 59 / 3.26 s / 2,492 ms; colección 55 / 3.77 s / 2,571 ms; producto 48 / 3.97 s / 2,046 ms.

**Ni quitar las apps ni los cambios del tema dan una mejora medible aquí.** Las diferencias son menores que la variación entre corridas iguales.
- Apps: el bloqueo de Gorgias (600–900 ms) desapareció, pero Google sigue cargando triplicado (1.0–1.5 s de bloqueo) y Facebook ~0.5 s. La comparación con ayer es entre días distintos.
- Tema: la imagen principal llega antes respecto al primer pintado (LCP − FCP baja 70–270 ms en las tres páginas), pero en colección y producto el primer pintado sale ~0.3 s más tarde en la copia, y el resultado neto es cero. Probable causa: la precarga con prioridad alta compite con el CSS.

## Cambios de esta ronda

| Commit | Cambio |
|---|---|
| `366054f` | Revierte D (chat de Gorgias diferido) |
| `ba15e1f` | C. Tipografías: Baskervville 400 + 600 y Fraunces 500 |
| `e144c14` | E. Precarga de la imagen principal en producto y colección |
| (sin archivo en git) | `config/settings_data.json` de la copia igualado al del publicado (checksum idéntico `3c2c7d41…`) |

`layout/theme.liquid` y `snippets/ij-head.liquid` de la copia tienen el mismo checksum que los de esta carpeta.

## Restos de apps encontrados

| Qué | Dónde | Estado |
|---|---|---|
| CSS para ocultar el botón de chat de Gorgias (`#chat-button`, `#chat-input`, `#mount-floating-engagement-widget`) | `layout/theme.liquid`, bloque `<style>` justo antes de `</head>` | **Sin borrar, espera tu visto bueno** |
| Entrada del embed de Gorgias | `config/settings_data.json` de la copia | Quitada al igualar con el publicado |
| Entrada del embed de Shopify Forms (desactivada) | `config/settings_data.json` de la copia | Quitada al igualar con el publicado |
| `snippets/ij-defer-chat.liquid` (mi snippet del cambio D) | copia | Ya no se usa. No pude borrarlo: la herramienta bloquea borrar archivos. Bórralo en Editar código |
| Mercado Pago Banner | — | No encontré nada |

Alcance de la búsqueda: nombres de todos los archivos del tema, HTML de portada, colección y producto, y los archivos que edité. No tengo búsqueda de texto dentro de los ~230 archivos, así que puede quedar algo en plantillas que no abrí (contacto, carrito, páginas).

## Tipografías: sí hay un cambio visible, pequeño

Se descargan 3 archivos propios en vez de 5–6 (ya no bajan Baskervville 500 y 700 ni Fraunces 400).
Comparé publicado contra copia en celular y computadora (capturas en `fuentes/aplicado/`):
- Menú de computadora: un poco más grueso (peso 500 → 600) y ~7 px más ancho.
- Subtítulos de tarjetas y de producto ("Collar") y etiquetas de la ficha técnica: un poco más gruesos (Fraunces 400 → 500).
- Títulos, precios, botones y texto: sin cambio.
Si no lo quieres, se revierte el commit `ba15e1f`.

## Pruebas manuales antes de publicar

1. Hero de la portada en celular y en computadora.
2. Personalizador del tema: abrir portada, un producto y una colección (ahora el layout captura el contenido en las tres).
3. Producto: galería, cambio de variante, zoom, video; colección: filtros, orden y paginación.
4. Formulario de Klaviyo: que aparezca y que un correo de prueba llegue a Klaviyo.
5. Reseñas de Judge.me en producto y estrellas en tarjetas.
6. Compra de prueba con Mercado Pago.
7. Menú de computadora y subtítulos: que el grosor nuevo te parezca bien.
8. Botón "Elegir opciones" de las tarjetas: en mi captura del publicado se veía más tenue que en la copia; creo que es el momento de la captura, confírmalo a ojo.
