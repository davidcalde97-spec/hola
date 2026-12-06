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

## Actualización v2 (imágenes finales del paquete de creativos)

El tema "Imperial Jewelry — Navidad 2026" ya está publicado, así que estos cambios viven en una copia sin publicar:
**"Imperial Jewelry — Navidad 2026 (v2 París)"**, ID 162272379066.
Vista previa: https://imperialjewelry.com.mx/?preview_theme_id=162272379066

- Imagen de París → nueva tarjeta en "Piezas con espíritu navideño" y módulo en la ficha del Arete Arracada Panal de Oro 10K, 15 mm (78231ML).
- Imágenes finales de 78309 (Santas), 86270 (muñeca de nieve) y AN-30 / 82201ML (elfo) → portada de sus videos en la galería y en sus fichas.
- Archivos nuevos en Contenido → Archivos: `navidad-2026-foto-78231-paris.jpg`, `navidad-2026-foto-78309-santas.jpg`, `navidad-2026-foto-86270-nieve.jpg`, `navidad-2026-foto-an30-elfo.jpg`.
- Archivos de tema modificados: `assets/ij-navidad.css`, `sections/ij-navidad-videos.liquid`, `sections/ij-navidad-ficha.liquid`, `snippets/ij-navidad-video.liquid`.

Para aplicarlos a la tienda hay que publicar la copia v2.

## Actualización v3 (gargantilla de corazón y video del osito polar)

Copia sin publicar: **"Imperial Jewelry — Navidad 2026 (v3 corazón)"**, ID 162272542906.
Vista previa: https://imperialjewelry.com.mx/?preview_theme_id=162272542906

- Video de la gargantilla de corazón → enlazado a la Gargantilla Italiana 10K de Corazón Inflado y Bolas Tricolor (80617ML), en la galería y en su ficha.
- Video del osito polar (16:9) → ficha del Anillo de Oro 10K con Corazón Rodinado (78304ML–78306ML). Archivos: `navidad-2026-video-78305-oso.mp4` y `-poster.jpg`.

## Actualización v4 (bloque "Momentos")

Copia sin publicar: **"Imperial Jewelry — Navidad 2026 (v4 momentos)"**, ID 162273427642.
Vista previa: https://imperialjewelry.com.mx/?preview_theme_id=162273427642

- Sección nueva `sections/ij-navidad-momentos.liquid` ("Navidad · Momentos") en la portada, después de los videos: las dos imágenes de ambiente (`navidad-2026-momento-paseo.jpg`, `navidad-2026-momento-regalo.jpg`) con texto y botón a Regalos de Navidad. Tiene casilla "Mostrar" y textos editables en el personalizador.
- Archivos modificados: `layout/theme.liquid` (una línea), `assets/ij-navidad.css`.
- Video de la cadena plateada (`navidad-2026-video-cadena-santa.mp4`) → quinta tarjeta de la galería, sin producto ligado; enlaza a Regalos de Navidad.

## Actualización v5 (videos de CDMX y del tren)

Copia sin publicar: **"Imperial Jewelry — Navidad 2026 (v5 CDMX y tren)"**, ID 162302034106.
Vista previa: https://imperialjewelry.com.mx/?preview_theme_id=162302034106

- Bloque "Navidad · Momentos": ahora son cuatro tarjetas (dos videos de la Ciudad de México y las dos imágenes de París), con título centrado y botón a Regalos de Navidad.
- Video del tren (16:9) → ficha de la Gargantilla Italiana 10K de Tres Corazones Inflados y Aros (79218ML).
- Video del reno con estuche → Collar de Cruz de Tubo y Cristo Rodinado de Oro de 10K (79035ML), en la galería y en su ficha. La galería tiene seis tarjetas; en computadora se ven cinco y la sexta (cadena plateada) aparece al desplazar de lado.

## Actualización v6 (muñeco de nieve con cadena grano de café)

Copia sin publicar: **"Imperial Jewelry — Navidad 2026 (v6 grano de café)"**, ID 162307899578.

- Video del muñeco de nieve → Cadena de Oro Italiano 10K, Estilo Grano de Café (78296ML): segunda tarjeta de "Piezas con espíritu navideño" (recorte vertical) y ficha del producto (4:3 completo).
- Archivos nuevos: `navidad-2026-video-78296-cafe(.mp4, -poster.jpg)` y `navidad-2026-video-78296-cafe-vertical(.mp4, -poster.jpg)`.

## Actualización v10 (arracada en snowboard, 78231)

Copia sin publicar: **«Imperial Jewelry | Navidad arracada snowboard - prueba»**, ID 162351186106, creada a partir del tema publicado
«Imperial Jewelry | Navidad duende vertical - prueba» (ID 162314387642). El tema publicado no se modificó.
Vista previa: https://imperialjewelry.com.mx/?preview_theme_id=162351186106

- En «Piezas con espíritu navideño», la tarjeta del Arete Arracada Panal de Oro 10K, 15 mm (78231ML) ahora muestra el video del snowboard en lugar de la foto de París.
- Archivos nuevos en Contenido → Archivos: `navidad-2026-video-78231-snowboard.mp4` (sin audio, 1.6 MB) y `navidad-2026-video-78231-snowboard-poster.jpg`.
- Archivo de tema modificado: `sections/ij-navidad-videos.liquid`. La foto de París sigue en la ficha del producto.

## Actualización v11 (sin la sección «La ciudad se envuelve para regalo»)

El tema «Imperial Jewelry | Navidad arracada snowboard - prueba» (ID 162351186106) ya es el tema publicado.
- Se quitó de la portada la llamada a `ij-navidad-momentos` en `layout/theme.liquid`. El archivo de la sección y sus videos se conservan; para recuperarla basta volver a poner esa línea.
- El cambio está guardado en el tema como versión pendiente; no se ve en la tienda hasta publicarlo.
