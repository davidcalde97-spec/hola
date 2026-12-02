# Imperial Jewelry — Navidad 2026

Tema: **Imperial Jewelry — Navidad 2026** (ID 162271133882), copia del tema publicado. Sin publicar.
Vista previa: https://imperialjewelry.com.mx/?preview_theme_id=162271133882

## Qué cambia frente al tema actual

| Dónde | Cambio | Archivo del tema |
|---|---|---|
| Inicio | Portada navideña (sustituye al banner principal) | `sections/ij-navidad-hero.liquid` |
| Inicio | Carrusel "Regalos que brillan" con la colección Regalos de Navidad | `sections/ij-navidad-regalos.liquid` |
| Inicio | Galería "Piezas con espíritu navideño" (3 videos) | `sections/ij-navidad-videos.liquid` |
| Colecciones | Banda discreta con enlace a los regalos | `sections/ij-navidad-banda.liquid` |
| Fichas | Módulo de campaña en 4 productos con creativo confirmado | `sections/ij-navidad-ficha.liquid` |
| Encabezado | Enlace "Regalos de Navidad" y barra de anuncios | `sections/header-group.json` |
| Todo | Estilos, script de videos e interruptor | `assets/ij-navidad.css`, `assets/ij-navidad.js`, `snippets/ij-navidad-activa.liquid`, `snippets/ij-navidad-video.liquid` |
| Todo | Llamadas a las secciones | `layout/theme.liquid`, `sections/ij-split-banner.liquid` |

Fuera del tema: colección **Regalos de Navidad** (`/collections/regalos-de-navidad`, 12 productos) y 10 archivos
`navidad-2026-*` en Contenido → Archivos.

## Materiales y producto al que enlazan

| Material | Ubicación | Producto |
|---|---|---|
| Imagen del reno (79638) | Portada de inicio y ficha del producto | Arracada Diamantada Bangle de Oro 10K Estilo Panal, 15 X Dorado, 1.2 cm (79638ML) |
| Video muñeco de nieve | Galería de videos y ficha | Cadena de Oro 10K Barbada Hueca 5.1mm (86270ML / 86271ML) |
| Video Santas con estuche | Galería de videos y ficha | Anillo de Compromiso de Oro 10K con Piedras Zirconia (78309ML y demás medidas) |
| Video del elfo (horizontal) | Ficha del producto | Anillo de Compromiso Promesa de Plata con Moissanita (82201ML–82204ML; fotos "AN-30_White") |
| Video gargantilla de corazón | Galería de videos | Búsqueda "corazón inflado" (ver pendientes) |
| Video cadena plateada con Santa | No se usó | Ver pendientes |

## Pendientes

- **ZIP `Creativos_Navidad_por_SKU`**: no llegó a la conversación. Faltan los creativos de 78231 (París) y las
  imágenes fijas de 78309, 86270 y AN-30.
- **Gargantilla de corazón**: la misma fotografía se usa en 4 productos (80617ML, 78356ML, 78399ML y 86596ML).
  Falta saber cuál es el del video.
- **Cadena plateada con Santa**: no hay producto que coincida (la esclava 81119ML lleva placa y el video no).

## Cómo desactivar la campaña

1. **Todo de una vez:** no publicar este tema, o volver a publicar el tema normal.
2. **Dentro de este tema:** en Editar código, abrir `snippets/ij-navidad-activa.liquid` y cambiar `si` por `no`.
   Vuelve el banner principal y desaparecen las secciones navideñas. El enlace y la barra del encabezado se
   cambian en el personalizador (Encabezado).
3. **Por partes:** cada sección "Navidad · …" tiene una casilla "Mostrar" en el personalizador.
4. Al terminar la temporada: ocultar o borrar la colección Regalos de Navidad.
