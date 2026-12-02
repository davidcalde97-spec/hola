# Reporte de velocidad – Imperial Jewelry (dic 2026)

Copia de trabajo: **Velocidad dic-2026** (ID 162231025850), sin publicar.
Vista previa: https://imperialjewelry.com.mx/?preview_theme_id=162231025850
El tema publicado no se tocó.

## Resultado en una línea

La meta de LCP < 2.5 s **no se alcanzó**. En mis mediciones el LCP no cambió de forma
medible; lo único que mejoró con claridad es el tiempo de bloqueo de la portada (~15 %).
Lo que más pesa no está en el tema: son píxeles y apps (Google ×3, Facebook, Gorgias, Judge.me).

## Mediciones (Lighthouse móvil, mediana)

Corridas intercaladas antes/después, misma hora, vista previa sin barra (`&pb=0`).
Portada: 4 corridas por lado; colección y producto: 3.
Este entorno es más lento que PageSpeed y bloquea algunos dominios (google.com, facebook.com),
así que los valores absolutos no son comparables con tu 84/100; sirve la diferencia.
Lighthouse no mide INP; se reporta TBT (tiempo de bloqueo).

| Página | | Puntaje | LCP | TBT | CLS |
|---|---|---|---|---|---|
| Portada | Antes | 59 | 3.26 s | 2,492 ms | 0 |
| | Después | 61 | 3.48 s | 2,110 ms | 0 |
| Colección (cadenas-y-collares) | Antes | 55 | 3.77 s | 2,571 ms | 0 |
| | Después | 57 | 3.49 s | 2,297 ms | 0 |
| Producto (grano de café 10K) | Antes | 48 | 3.97 s | 2,046 ms | 0 |
| | Después | 49 | 4.04 s | 2,493 ms | 0 |

El LCP varía más de 1 s entre corridas iguales (portada "antes": 2.56 a 4.91 s), así que las
diferencias de LCP de la tabla están dentro del ruido. En una primera tanda (3 corridas, no
intercaladas) la portada dio 3.93 → 3.62 s; tampoco es concluyente.
En producto el chat se cargó dentro de la ventana de medición en las 3 corridas, por eso no baja el TBT.

## Cambios por commit (carpeta `velocidad-dic-2026/` del repositorio)

| Commit | Cambio | Archivos |
|---|---|---|
| `4dcf98d` | Base: archivos tal como están en el tema publicado | — |
| `f8e580d` | **A.** Precarga de la foto del hero en el `<head>` de la portada (solo celular). Srcset de celular 500/640/750/1000/1200 (antes 500/800/1200) | `layout/theme.liquid`, `sections/ij-split-banner.liquid` |
| `fb8c577` | **B.** `transition: all` → `transition: opacity` | `snippets/ij-head.liquid` |
| `bc425e8` | **D.** Chat de Gorgias diferido: primera interacción o ~4 s después de cargar | `snippets/ij-defer-chat.liquid` (nuevo), `snippets/ij-head.liquid` |

Cada commit se subió a la copia con el mismo contenido. No pude usar `shopify theme duplicate`
ni el CLI (no hay sesión del CLI aquí); dupliqué y edité por la API de Shopify.

## Hallazgos por punto

**A. Hero.** Ya tenía `fetchpriority="high"`, `loading="eager"`, sin transición ni opacidad animada.
El problema real: el `<head>` pesa ~150 KB (21 KB de Shopify, 46 KB de Judge.me, 24 KB de píxeles)
y la imagen aparece en el byte 183,000 del HTML. La precarga ahora queda en el byte ~22,000.

**B. `transition: all`.** No existe una regla global. Solo hay dos, muy acotadas (etiquetas de casillas
y botón de cerrar de ventanas). Corregidas, pero no influyen en el LCP.

**C. Tipografías.** No quité nada. Lo que se carga:
- Baskervville 400, 500, 600 y 700 (títulos y texto) — 4 archivos, ~70 KB.
- Fraunces 500 (antetítulos y subtítulos) — 1 archivo, 79 KB.
- GT Standard (3 archivos, ~190 KB): **no es del tema**. La carga Shopify para el botón
  "Seguir en Shop" del pie y el inicio de sesión con Shop. Solo se quita desactivando ese botón.
- Las fuentes del tema usan `font-display: fallback` (bloquea 100 ms como máximo). No lo cambié a
  `swap` porque no mejora el LCP y puede mover el texto al cargar; dime si lo quieres igual.
- La fuente del título del hero (Baskervville 400) ya se precarga.

Propuesta 1 (recomendada): Baskervville 400 + 600 y Fraunces 500. Los pesos 500 y 700 se dibujan
con 600. Ahorra 2 archivos (~35 KB). En las capturas casi no se nota.
Propuesta 2: además quitar Fraunces (ahorra 79 KB más); cambia el estilo de antetítulos y subtítulos.
Capturas en `fuentes/` (portada y producto: antes, propuesta 1, propuesta 2).

**D. Scripts de terceros.**
- **Gorgias chat:** diferido (commit D). Probado: 0 archivos del chat durante la carga; el botón
  aparece ~4 s después o al primer desplazamiento/toque.
- **Google Tag Manager ×3:** ninguna carga está en el tema.
  1. `AW-17386096213` (Google Ads) – app Google & YouTube.
  2. `GT-TX26GSGS` – app Google & YouTube.
  3. `GT-TX26GSGS` otra vez – un **píxel personalizado** en Configuración → Eventos de clientes
     (píxel 203423930), que además carga GA4 `G-8LCWR4CW29`.
  El duplicado es el 3. No lo toqué. Revisa si ese píxel personalizado envía algo que la app de
  Google no envíe ya; si no, desconéctalo y confirma en GA4 y Google Ads que las conversiones siguen llegando.
- **content.9gtb.com:** es **Gorgias Convert** (campañas y mensajes emergentes de Gorgias). Lo inserta
  el mismo app embed de Gorgias. No lo toqué. Si no usas campañas de Convert, se puede apagar desde Gorgias.
- **Mercado Pago Banner:** no aparece en portada, colección ni producto; solo está Mercado Pago
  Antifraud, que no toqué.
- **Píxel de Facebook:** sin cambios.

**E. JS, CSS e imágenes.** Todo el JS del tema es `type="module"` o `defer`; no hay scripts
bloqueantes. CSS bloqueante: `theme.css` (151 KB) e `ij-rediseno.css` (27 KB), ambos necesarios.
Las imágenes bajo el pliegue ya usan `loading="lazy"` con ancho y alto, salvo dos logos pequeños
del pie (Mercado Libre y monograma). No los cambié: ahorro mínimo.

## Qué recomiendo quitar o cambiar (no lo hice)

1. **Píxel personalizado de Google duplicado** (~0.5 s de bloqueo). Es lo de mayor impacto.
2. **Judge.me:** mete 46 KB de HTML/CSS en el `<head>` de todas las páginas. Revisa en su panel si se
   puede cargar el widget solo en producto.
3. **Botón "Seguir en Shop"** del pie: trae GT Standard y varios scripts de Shop.
4. **Gorgias Convert** si no lo usas.
5. Siguiente paso de tema, si lo apruebas: precarga de la imagen principal también en producto y
   colección (ahí el `<head>` pesa 160–217 KB), y la propuesta 1 de tipografías.

## Riesgos y pruebas a mano en la vista previa

- **Chat:** que el botón aparezca a los ~4 s y al primer toque; abrir una conversación; que siga
  oculto con el carrito abierto y en la página del carrito.
- **Portada:** que el hero se vea igual en celular y computadora. El cambio A hace que el layout
  capture el contenido de la portada; revisa también el personalizador de temas en la portada.
- **Carrito y pago con Mercado Pago:** no se tocó nada, pero haz una compra de prueba.
- **Suscripción y reseñas de Judge.me:** sin cambios; confirma que cargan en producto.
- **Casillas de filtros y botón de cerrar de ventanas:** que el efecto al pasar el cursor siga igual.
- El chat diferido depende de la URL `config.gorgias.chat/bundle-loader/`. Si Gorgias la cambia,
  el chat vuelve a cargarse de la forma normal (no se rompe).
