# Diflor · «Del oro a tus manos»

Corto de joyería y landing privada con película al scroll, para el anillo de compromiso de oro 10K con zirconia (talla 7, SKU 78312ML). Estado al 10 de diciembre de 2026.

## Estado

| Parte | Estado |
|---|---|
| Película (imagen inicial + 5 clips) | **No generada.** El saldo de Higgsfield no alcanza. No se lanzó ninguna generación. |
| Storyboard y prompts | Listos: `storyboard.md` y `prompts/prompts.json`. |
| Referencias del anillo | Listas: `referencias-anillo/`. |
| Marca Diflor | Logotipo oficial y paleta documentada: `marca/`. |
| Landing | Prototipo funcional con **animática provisional** en lugar de la película: `landing/`. |
| Scripts de ensamblado | Listos y probados con la animática: `herramientas/`. |
| MP4 | Solo la animática (`entregables/animatica-provisional_NO-es-la-pelicula.mp4`). No es la película. |

Nada se publicó, no se activaron anuncios y no se cambió nada en Shopify (solo consultas de lectura).

## Créditos de Higgsfield

| Concepto | Costo cotizado hoy |
|---|---|
| Imagen inicial · Seedream 5.5 · 2K · 16:9 | 1.5 |
| Clips 1 a 4 · MAGI-2 · 1080p · 6 s (15 c/u) | 60 |
| Clip 5 · MAGI-2 · 1080p · 8 s | 20 |
| **Total** | **81.5** |

- **Saldo de la cuenta:** 74.5 créditos (plan lite).
- **Faltan:** 7 créditos para una pasada sin repeticiones.
- **Créditos usados en este trabajo:** 0.
- La cotización vigente coincide con la estimación del PDF (81.5). No incluye repeticiones: cada clip de 6 s que haya que repetir cuesta 15 y el de 8 s cuesta 20.
- Otras duraciones cotizadas como referencia: 5 s = 12.5 créditos, 4 s = 10 créditos.

## Producto verificado en Shopify

- Ficha: https://imperialjewelry.com.mx/products/anillo-de-compromiso-de-oro-10k-con-piedra-zirconia
- Enlace directo a la variante: `?variant=46252403196090`
- Variante **Talla 7 → SKU 78312ML**, $4,799.00 MXN, 17 en existencia, disponible.
- Las demás tallas tienen otro SKU (6: 78657ML, 6.5: 78314ML, 7.5: 78315ML, 8: 78313ML, 8.5: 78316ML).
- La variante no tiene fotos propias: la ficha usa una sola galería para todas las tallas. Los archivos de la galería se llaman `050_78312_…`, es decir, corresponden a este SKU. El diseño es el mismo en todas las vistas.
- La joya **no es un solitario liso**: zirconia central redonda en cuatro uñas, una baguette a cada lado y pavé en los hombros.

### Referencias (`referencias-anillo/`)

| Archivo | Vista | Origen en la galería |
|---|---|---|
| `originales/78312ML_frente.jpg` | Frente (a través del aro) | posición 10 · `050_78312_00009` |
| `originales/78312ML_perfil.jpg` | Perfil | posición 20 · `050_78312_00008` |
| `originales/78312ML_superior.jpg` | Superior | posición 14 · `050_78312_00001` |
| `originales/78312ML_tres-cuartos.jpg` | Tres cuartos | posición 21 · `050_78312_00010` |
| `originales/78312ML_detalle-engaste.jpg` | Acercamiento del engaste | posición 16 · `050_78312_00003` |
| `originales/78312ML_portada-ficha.jpg` | Foto principal de la ficha | posición 1 · `050_78312_00004` |
| `originales/78312ML_en-mano-A.jpg`, `-B.jpg` | En la mano | posiciones 4 y 7 |
| `recortes/*_recorte.png` | Los mismos, con fondo transparente | generados con `herramientas/preparar_recursos.py` |

La foto principal es una vista en tres cuartos acostada; no sirve como frente ni como perfil, por eso se tomaron las posiciones 10 y 20. Los recortes solo quitan el fondo blanco; no se redibujó nada. Están pensados para fondos claros (queda un resto mínimo de sombra de estudio bajo el aro).

## Marca Diflor

- Logotipo oficial descargado de diflor.com: `marca/Logotipo-Diflor-WEB-03_original-3300x1772.jpg` (original) y `marca/Logotipo-Diflor-WEB-03-1024x550.jpg` (el recurso del encabezado). `marca/Logotipo-Diflor_transparente-1600.png` es el mismo archivo con el blanco convertido en transparencia, para posproducción.
- No se localizó un brand kit utilizable. En Dropbox hay un «MANUAL DE IDENTIDAD CORPORATIVA.pdf» (89 MB), pero no se pudo leer: supera el límite de 5 MB del conector y la descarga directa está bloqueada en esta sesión. Si es el manual de Diflor, conviene contrastar la paleta con él.
- Colores tomados del kit global del sitio (`diflor.com/wp-content/uploads/elementor/css/post-6.css`):

| Uso | HEX |
|---|---|
| Texto de marca y «DI» del logotipo (azul marino) | `#25346C` |
| Color primario del sitio (azul) | `#5567A3` |
| Acento del sitio y «flor» del logotipo (oro) | `#DDBC22` |
| Secundario del sitio y fondo del logotipo | `#FFFFFF` |

- Derivados solo para la película y la landing (no son colores de marca): noche `#0A0E1D` y marfil `#F6F1E7`.
- Tipografías del sitio: Playfair Display (títulos), Roboto (texto), Courgette (manuscrita).
- No se usan colores de Imperial Jewelry ni de AURELLE.

## Landing (`landing/`)

- `index.html`: página única en español. Capítulos «El origen», «La fusión», «El molde», «El detalle» y cierre con enlace a la variante talla 7. Progreso discreto abajo. Botón «Movimiento reducido» (y respeta la preferencia del sistema): cambia la película por cinco imágenes fijas.
- Carga progresiva: primero 1 de cada 16 cuadros y luego afina; en teléfono se queda en la mitad de los cuadros y con ahorro de datos en una cuarta parte.
- En pantallas verticales el recorte sigue al anillo (tabla `foco` en la configuración `PELICULA` del HTML) y el texto del cierre baja a una hoja inferior.
- `frames/`: 192 cuadros WebP 1280×720 (2.1 MB) de la **animática provisional**. No es la película: son formas y luz generadas por código (`herramientas/animatica_provisional.py`) con la foto real del anillo y una foto real de la galería. Sin IA y sin créditos.
- `preview-privada.html`: la misma página en el formato de la vista previa privada (`herramientas/construir_preview.py`).
- Para verla en local: `cd landing && python3 -m http.server 8000`.
- No está publicada en ningún dominio ni enlazada desde la tienda. Lleva `noindex`.

## Cómo retomar cuando haya saldo

1. Confirmar saldo y cotización (81.5 más el margen para repeticiones que se apruebe).
2. Generar la imagen inicial con el prompt de `storyboard.md`.
3. Clips 1 a 5 en orden; después de cada uno, `herramientas/ultimo_fotograma.sh` y revisión visual antes del siguiente.
4. Aplicar el protocolo de fidelidad de la joya (`storyboard.md`) en los clips 4 y 5.
5. `herramientas/revisar_uniones.sh`, `herramientas/ensamblar.sh` (añade el logotipo oficial), y comparar la joya con las referencias.
6. `herramientas/extraer_fotogramas.sh pelicula.mp4 12`, ajustar `PELICULA` en `landing/index.html` y regenerar la preview.

## Fuentes

- Referencia creativa: «AURELLE Prompt Pack · Sanjai Builds» (PDF de 12 páginas). Se adaptó el método; no se copiaron nombre, textos ni paleta.
- Producto: Shopify Admin de la tienda (solo lectura) y CDN de la ficha.
- Marca: https://diflor.com/ (logotipo, colores del kit, tipografías, lema «La joya que hay en ti»).
- Higgsfield: saldo y cotizaciones consultados el 10 de diciembre de 2026.
