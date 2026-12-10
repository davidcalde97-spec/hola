# Diflor · «Del oro a tus manos»

Corto de joyería y landing privada con película al scroll, para el anillo de compromiso de oro 10K con zirconia (talla 7, SKU 78312ML). Estado al 10 de diciembre de 2026.

## Estado

| Parte | Estado |
|---|---|
| Película | **Generada y ensamblada:** `entregables/diflor_del-oro-a-tus-manos_1920x1080_24fps.mp4` (1920×1080, 24 fps, 32.6 s, sin audio). |
| Clips y fotogramas clave | `entregables/clips/` (los cinco clips usados y la primera versión descartada del clip 4) y `entregables/fotogramas-clave/`. |
| Storyboard y prompts | `storyboard.md` y `prompts/prompts.json`; se usaron sin cambios. |
| Referencias del anillo | `referencias-anillo/`. |
| Marca Diflor | Logotipo oficial y paleta documentada: `marca/`. |
| Landing | Con los fotogramas de la película real: `landing/`. |

Nada se publicó en ningún dominio, no se activaron anuncios y no se cambió nada en Shopify (solo consultas de lectura).

## Créditos de Higgsfield

| Generación | Modelo | Créditos |
|---|---|---|
| Imagen inicial · 2K · 16:9 | Seedream 5.5 | 1.5 |
| Clips 1 a 4 · 1080p · 6 s (15 c/u) | MAGI-2 | 60 |
| Clip 5 · 1080p · 8 s | MAGI-2 | 20 |
| Repetición del clip 4 (aprobada) | MAGI-2 | 15 |
| **Total usado** | | **96.5** |

- Saldo antes de generar: 274.5 créditos; después: 178.
- Sonido y «enhance prompt» apagados en todos los clips.

## Qué se hizo con la joya

- **Clip 4, primera versión (descartada):** el modelo dibujó un anillo distinto (aro grueso y rosado, baguettes grandes, tres piedras de pavé por lado). Se guardó en `entregables/clips/clip4_primera-version_descartada.mp4`; comparación en `fotogramas-clave/comparacion_clip4-primera-version_vs_foto-real.jpg`.
- **Clip 4, versión usada:** se repitió dando al modelo dos fotogramas: el inicial (último del clip 3) y, como final, un fotograma con el **recorte de la foto real de frente** compuesto sobre el fondo marfil (`04_fotograma-final-impuesto_anillo-real.png`, hecho con `herramientas/sustituir_anillo_clip4.py`). Es la única unión con fotograma final impuesto; se hizo para que la joya llegara a la forma real. Resultado: el anillo sale del metal ya con aro delgado, cuatro uñas, una baguette por lado e hilera de pavé, sin corte ni disolvencia. Ver `comparacion_clip4_vs_foto-real.jpg`.
- En esa versión el anillo es una interpretación del modelo guiada por la foto, no la foto misma: mientras sale del metal se ve anaranjado por el calor y con una gota en la base del aro.
- **Clip 5:** parte del fotograma con el anillo real. El modelo lo llevó a la mano conservando piedra redonda en cuatro uñas, baguette a lo largo del aro y una hilera de pavé. Diferencias frente a las fotos: el aro se ve algo más ancho, la baguette algo más grande y la hilera muestra unas siete piedras. Ver `comparacion_cierre_vs_fotos-reales.jpg`.
- El logotipo del cierre es el archivo oficial, sobrepuesto en posproducción los últimos 3 s.
- Uniones: cada clip empieza en el último fotograma exacto del anterior. Revisión en `uniones_pelicula-final.jpg`; el detector de cambios de escena no marcó ningún corte.
- Los clips salen de MAGI-2 a 25 fps; el ensamblado los pasa a 24 fps.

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

- `index.html`: página única en español. Capítulos «El origen», «La fusión», «El molde», «El detalle» y cierre solo con el logotipo oficial de Diflor (sin nombre, datos ni SKU del anillo) y un solo botón «Conoce más» que lleva a diflor.com (por indicación tuya). Progreso discreto abajo. Botón «Movimiento reducido» (y respeta la preferencia del sistema): cambia la película por cinco imágenes fijas.
- Carga progresiva: primero 1 de cada 16 cuadros y luego afina; en teléfono se queda en la mitad de los cuadros y con ahorro de datos en una cuarta parte.
- En pantallas verticales el recorte sigue al anillo (tabla `foco` en la configuración `PELICULA` del HTML) y el texto del cierre baja a una hoja inferior.
- `frames/`: 391 cuadros WebP 1280×720 (12 MB) de la película real, a 12 por segundo (la página funde cada cuadro con el siguiente para que el scroll se vea continuo) y sin el logotipo sobrepuesto (la página ya lo lleva). En escritorio el cierre va sobre una tarjeta marfil; en teléfono la escena sube para que el anillo quede sobre la hoja inferior.
- `preview-privada.html`: la misma página en el formato de la vista previa privada (`herramientas/construir_preview.py`).
- Para verla en local: `cd landing && python3 -m http.server 8000`.
- No está publicada en ningún dominio ni enlazada desde la tienda. Lleva `noindex`.

## Cómo se rehace

1. Imagen inicial y clips 1 a 5 con los prompts de `storyboard.md`; después de cada clip, `herramientas/ultimo_fotograma.sh` y subir ese fotograma como `start_image` del siguiente.
2. Clip 4: se genera con `start_image` (último del clip 3) y `end_image` (`04_fotograma-final-impuesto_anillo-real.png`); ese mismo fotograma es el `start_image` del clip 5.
3. `LOGO_POS="1340:50" herramientas/ensamblar.sh salida.mp4 clip1 … clip5 marca/Logotipo-Diflor_transparente-1600.png 3`.
4. Cuadros de la landing y `herramientas/construir_preview.py`.

## Fuentes

- Referencia creativa: «AURELLE Prompt Pack · Sanjai Builds» (PDF de 12 páginas). Se adaptó el método; no se copiaron nombre, textos ni paleta.
- Producto: Shopify Admin de la tienda (solo lectura) y CDN de la ficha.
- Marca: https://diflor.com/ (logotipo, colores del kit, tipografías, lema «La joya que hay en ti»).
- Higgsfield: saldo y cotizaciones consultados el 10 de diciembre de 2026.
