# Conversión móvil: copia de prueba (dic 2026)

Copia sin publicar: **«Imperial Jewelry | Conversión móvil - prueba»**, ID 162312356026, creada a partir del tema publicado
«Imperial Jewelry — Navidad 2026 (v7 tren reel)» (ID 162308358330). El tema publicado no se modificó.

Vista previa: https://imperialjewelry.com.mx/?preview_theme_id=162312356026

## Archivos cambiados (un commit por grupo de cambios)

| Archivo | Cambio |
|---|---|
| `locales/es.json` | Textos de envío: preparación (1 a 3 días hábiles) separada de la entrega (3 a 5; hasta 7 en zonas rurales), según la política de envíos. |
| `snippets/buy-buttons.liquid` | Aviso bajo el botón de compra: indica envío gratis cuando todas las variantes cuestan $1,999 o más; plazos en un renglón aparte. |
| `snippets/cart-shipping-summary.liquid` | Carrito: renglón «Preparación del pedido» además de «Entrega una vez enviado». |
| `templates/product.product-page-v2.json`, `templates/page.faq.json` | Pregunta «¿Cuánto tarda en llegar mi pedido?»: agrega el plazo de preparación. |
| `assets/ij-rediseno.css` | Móvil: campos a 16px (iOS ya no acerca la pantalla), etiquetas de filtros activos tocables completas (40px), campos de precio de 44px, puntos de la galería en un renglón, área táctil de «Guía de tallas». |
| `assets/ij-rediseno.js` | El punto activo de la galería se mantiene a la vista. |
| `sections/ij-navidad-hero.liquid`, `sections/ij-navidad-videos.liquid`, `sections/ij-navidad-momentos.liquid`, `snippets/ij-navidad-video.liquid` | Imagen principal y portadas de video de Navidad en tamaños adaptados al celular. |

No se tocaron precios, promociones, inventario, catálogo, URLs, políticas, analítica, integraciones ni checkout.

## Medición de laboratorio

`perf-antes.json` y `perf-despues.json`: Chromium emulando iPhone 13, red de 1.6 Mbps con 150 ms de latencia y CPU 4x más lento,
3 cargas por página, sin caché, ambos temas con `preview_theme_id`. Son mediciones de laboratorio, no datos de clientes reales.

## Capturas

Carpeta `capturas/`: antes (tema publicado) y después (copia de prueba), en móvil.
