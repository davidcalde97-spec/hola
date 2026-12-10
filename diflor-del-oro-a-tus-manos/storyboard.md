# Storyboard y prompts · «Del oro a tus manos» (Diflor)

Adaptación original del método del *AURELLE Prompt Pack* (una imagen inicial y cinco clips encadenados que forman una sola toma) para Diflor. Solo se toma el método: los textos, el escenario, la paleta y la joya son propios.

- **Producto:** anillo de compromiso de oro 10K con zirconia, talla 7, **SKU 78312ML**.
- **Concepto:** «Del oro a tus manos», en un taller joyero mexicano contemporáneo. Cierre: «La joya que hay en ti».
- **Formato:** 16:9, 1920×1080, 24 fps, aprox. 32 s (6 + 6 + 6 + 6 + 8 s), sin audio generado.
- **Estado:** **nada generado todavía.** El saldo de Higgsfield no alcanzaba (ver `LEEME.md`).

## Reglas de continuidad

1. Cada clip usa como `start_image` el **último fotograma exacto** del clip anterior (`herramientas/ultimo_fotograma.sh`). Nunca se reutiliza la imagen inicial.
2. **Sin `end_image`** en ningún clip: todos cambian de escena y un fotograma final impuesto provoca disolvencias.
3. La cámara sigue un solo objeto: la pepita, el chorro, el anillo.
4. Luz: un solo haz cálido **desde arriba a la derecha** en la roca; después solo el resplandor del metal; al final, luz marfil con sol cálido otra vez **desde arriba a la derecha**. Sombras azul-negro en las escenas oscuras (derivadas del azul marino Diflor).
5. Sonido apagado y «enhance prompt» apagado.
6. Se revisa cada clip al salir (cortes, disolvencias, duplicados, deformaciones) antes de lanzar el siguiente. Si hace falta repetir y eso supera el presupuesto aprobado o el saldo, se detiene y se avisa.

## Lo que la película no afirma

Es una recreación artística. No dice que el oro se extrajo en México, ni que esta pieza se fabricó en ese taller, ni que el proceso mostrado corresponde a esta pieza. La landing lo aclara junto al botón. La piedra es **zirconia**: en ningún prompt ni texto se le llama diamante.

## La joya, tal como es (verificada en las fotos de la ficha)

Aro muy delgado de oro amarillo; una zirconia central redonda en canasta de **cuatro uñas**; **una baguette a cada lado** de la piedra central, montada a lo largo del aro; **una hilera de piedras redondas pequeñas en pavé** en cada hombro; mitad inferior del aro lisa. No es un solitario liso ni tiene seis uñas.

Descripción que se inserta en los prompts donde aparece `{ANILLO}`:

```text
a very slim polished yellow gold band; one large round brilliant-cut clear white cubic zirconia held high in a four-prong basket setting with small rounded claw tips; directly beside the centre stone, on each shoulder, one small clear baguette-cut stone set lengthwise along the band; after each baguette, a single row of tiny round clear pave stones running part of the way down the shoulder; the lower half of the band is plain polished gold
```

No se indican milímetros ni quilates de la piedra porque la ficha no los publica.

## Protocolo de fidelidad de la joya

MAGI-2 no admite imágenes de referencia cuando se usa `start_image`, así que en los clips 4 y 5 el anillo depende del texto y **es probable que el modelo lo altere** (número de uñas, baguettes, pavé). Por eso:

1. Al salir el clip 4, comparar su último fotograma con `referencias-anillo/originales/78312ML_frente.jpg`.
2. Si la joya no coincide, **no regenerar a ciegas**: componer el anillo real con `herramientas/componer_anillo.py` usando `referencias-anillo/recortes/78312ML_frente_recorte.png` sobre los fotogramas finales del clip 4 (el prompt pide que el anillo quede quieto, de frente y centrado el último segundo justamente para permitirlo). Ese fotograma compuesto pasa a ser el `start_image` del clip 5.
3. En el cierre, si el anillo sobre la mano no coincide, el plano final se resuelve con la foto real: placa final con el recorte del anillo real y el logotipo oficial.
4. El logotipo nunca se genera con IA: se añade en posproducción (`herramientas/ensamblar.sh`) y en la landing desde el archivo oficial.

## Escenas

### Fotograma inicial · La veta

Higgsfield · Imagen · Seedream 5.5 · 16:9 · 2K · sin referencias · **1.5 créditos** (cotizado el 10 dic 2026).

El tercio izquierdo queda oscuro a propósito: ahí va el título de la landing.

```text
Cinematic wide shot inside a dark underground rock gallery. A rough, damp wall of dark volcanic rock is crossed by a thick vein of raw native gold that runs diagonally from the lower right corner up toward the upper left, glinting. One narrow shaft of warm light drops from a fissure in the upper right, full of slowly floating dust, and rakes across the vein. Deep blue-black shadows; the left third of the frame is dark, empty space. Low angle, 24mm lens, deep focus, fine film grain, the opening shot of a contemporary fine-jewellery film. No people, no tools, no text, no logos, no watermark.
```

### Clip 1 de 5 · La veta (6 s) → capítulo de la landing: «El origen»

La cámara recorre la veta, una pepita se desprende y la cámara cae con ella.

Higgsfield · Video · MAGI-2 · 16:9 · 1080p · 6 s · sonido apagado · enhance prompt apagado · **15 créditos**.
Fotograma inicial: fotograma inicial (Seedream). Sin fotograma final.

```text
16:9. ONE CONTINUOUS SHOT, NO CUTS, ONE FLOWING CAMERA MOVE. Start exactly on the start frame. Real footage from a real cinema camera inside a dark rock gallery, a fine-jewellery film, slow motion like high-speed photography. The camera never leaves this rock wall: it travels along it, and the picture changes only because the camera moves. CAMERA: one smooth, unbroken move toward the right and slightly down, no zoom. 0 to 1.5 s: the camera glides forward along the glittering gold vein toward the largest lump of gold in it, dust turning slowly in the shaft of light. 1.5 to 3 s: still moving, now close on that lump; a hairline crack runs through the rock around it, and fine grit and tiny gold flakes trickle out. 3 to 4.5 s: the lump breaks loose with a small burst of gold flakes and dust and tips off the edge of the rock, turning slowly, heavy real gold. 4.5 to 6 s: the camera tilts down and sinks with the falling nugget, keeping it sharp in the centre of the frame, the rock sliding up out of the top of the frame, deep black below, and a warm orange glow rising from far beneath lights its underside. LOCK: the rock, the vein and the light stay exactly as in the start frame until the camera moves past them; exactly one nugget falls. One shaft of light from the upper right, deep blue-black shadows, rich true gold, fine grain. NEGATIVE: no cut, no dissolve, no crossfade, no fade, no scene change, no new rock, no jump to a different place, no zoom, no morphing, no second nugget, no people, no hands, no tools, no text, no logo.
```

### Clip 2 de 5 · El crisol (6 s) → capítulo de la landing: «La fusión»

La pepita cae por el tiro hasta el crisol del taller, salpica y se funde en un remolino.

Higgsfield · Video · MAGI-2 · 16:9 · 1080p · 6 s · sonido apagado · enhance prompt apagado · **15 créditos**.
Fotograma inicial: último fotograma exacto del clip 1. Sin fotograma final.

```text
16:9. ONE CONTINUOUS SHOT, NO CUTS, ONE FLOWING CAMERA MOVE. Start exactly on the start frame. Real footage from a real cinema camera, a fine-jewellery film, slow motion like high-speed photography. We look straight down a dark rock shaft; the gold nugget falls away from the camera toward the orange glow far below, and the camera dives after it. The picture changes only because the camera moves. CAMERA: one smooth, unbroken dive straight down, following the nugget, no zoom. 0 to 2 s: the nugget falls down the shaft, turning slowly; the rock walls rush past the edges of the frame; the orange glow below grows bigger and brighter. 2 to 3.5 s: the shaft opens out above a dark contemporary goldsmith's workshop, and the glow is a round graphite crucible full of molten gold seen from straight above, its surface bright orange-gold and slowly swirling; around it, in deep shadow, a workbench of dark volcanic stone and matte black steel. 3.5 to 4.5 s: the nugget drops into the molten gold with a heavy splash; glowing droplets leap up and fall back, rings ripple out across the surface. 4.5 to 6 s: the nugget sinks and melts into the liquid gold, its shape softening until it is gone into a slow spiral swirl; the camera keeps sinking toward the surface and ends looking straight down at the swirling molten gold filling most of the frame, a thin dark rim of the crucible around it, tiny sparks rising. LOCK: exactly one nugget, the same nugget as in the start frame, until it melts. Light comes only from the molten gold glowing up from below; deep blue-black shadows, rich orange-gold, heat shimmer, fine grain. NEGATIVE: no cut, no dissolve, no crossfade, no fade, no jump to a different place, no zoom, no morphing walls, no second nugget, no lava landscape, no flames, no people, no hands, no tongs, no text, no logo.
```

### Clip 3 de 5 · El vertido (6 s) → capítulo de la landing: «El molde»

La cámara sube desde el remolino, gira a una vista lateral y sigue el vertido hacia el molde de cantera.

Higgsfield · Video · MAGI-2 · 16:9 · 1080p · 6 s · sonido apagado · enhance prompt apagado · **15 créditos**.
Fotograma inicial: último fotograma exacto del clip 2. Sin fotograma final.

```text
16:9. ONE CONTINUOUS SHOT, NO CUTS, ONE FLOWING CAMERA MOVE. Start exactly on the start frame. Real footage from a real cinema camera in a dark, contemporary Mexican goldsmith's workshop, a fine-jewellery film, slow motion like high-speed photography. We start looking straight down into a round graphite crucible of swirling molten gold. The picture changes only because the camera moves. CAMERA: one smooth, unbroken crane move, no zoom. 0 to 2 s: the camera rises straight up away from the swirling gold; the round crucible gets smaller in the frame and the dark workshop appears around it: polished concrete, a workbench of dark volcanic stone, matte black steel, a few brass hand tools resting in shadow. 2 to 4 s: still rising, the camera tilts and swings round in a slow arc to a low side view at workbench height; now we see the crucible from the side, held in a black steel tilting cradle above the stone workbench, and beside it on the bench a small block of pale, cream-coloured cantera stone with a ring-shaped channel carved into its top. 4 to 6 s: the cradle slowly tips the crucible and a thin, glowing stream of molten gold pours from its lip and falls into the ring channel in the stone; the gold runs round the ring and fills it, glowing orange-gold, a few bright droplets and wisps of steam rising. The camera ends close on the side of the stone block with the bright stream still falling into it. LOCK: the crucible and the molten gold stay exactly as in the start frame; one crucible, one stone block. Light comes only from the glowing gold, warm orange on the pale stone and the steel, deep blue-black shadows everywhere else, fine grain. NEGATIVE: no cut, no dissolve, no crossfade, no fade, no jump to a different place, no zoom, no flames, no lava, no people, no hands, no gloves, no second crucible, no text, no logo, no signage.
```

### Clip 4 de 5 · La revelación (6 s) → capítulo de la landing: «El detalle»

El chorro se detiene y el anillo terminado emerge del metal, se enfría y queda quieto, de frente, en luz marfil.

Higgsfield · Video · MAGI-2 · 16:9 · 1080p · 6 s · sonido apagado · enhance prompt apagado · **15 créditos**.
Fotograma inicial: último fotograma exacto del clip 3. Sin fotograma final.

```text
16:9. ONE CONTINUOUS SHOT, NO CUTS, ONE FLOWING CAMERA MOVE. Start exactly on the start frame. Real footage from a real cinema camera, a fine-jewellery film, slow motion like high-speed photography. CAMERA: one smooth, unbroken move, no zoom. 0 to 1.5 s: the stream of molten gold thins and stops; the last drops fall into the glowing pool in the pale stone block; the camera glides forward and down toward the pool, which settles into a still, mirror-bright disc of orange-gold. 1.5 to 3 s: from the centre of the pool a finished ring slowly rises up out of the liquid gold, dripping, standing upright and facing the camera: a very slim polished yellow gold band; one large round brilliant-cut clear white cubic zirconia held high in a four-prong basket setting with small rounded claw tips; directly beside the centre stone, on each shoulder, one small clear baguette-cut stone set lengthwise along the band; after each baguette, a single row of tiny round clear pave stones running part of the way down the shoulder; the lower half of the band is plain polished gold. Thin threads of molten gold run off it and fall back into the pool. The camera rises with it. 3 to 4.5 s: as it climbs, the ring cools from glowing orange to polished warm yellow gold and the centre stone catches the light with one bright sparkle; soft white steam rises from the pool and billows up behind the ring, the ring staying sharp and visible in front of it the whole time. 4.5 to 6 s: the camera keeps rising with the ring above the steam; the steam thins into a soft, bright, ivory-white glow all around, like daylight through linen, and the ring comes to rest floating just above the centre of the frame, upright, facing the camera, perfectly sharp and clean, and it holds completely still for the final second. LOCK: exactly one ring, the same design from the moment it appears: very slim yellow gold band, four-prong basket, one round centre stone, one baguette on each side, one row of tiny pave stones on each shoulder; the stone block and the crucible stay exactly as in the start frame until the camera leaves them. Warm gold light and deep shadows at the start, soft bright ivory at the end, fine grain. NEGATIVE: no cut, no dissolve, no crossfade, no fade, no jump to a different place, no zoom, no second ring, no halo of stones around the centre stone, no extra stones, no six-prong setting, no coloured stones, no engraving, no ring changing shape, no hands, no people, no tongs, no flames, no text, no logo.
```

### Clip 5 de 5 · En tus manos (8 s) → capítulo de la landing: «Cierre Diflor»

El anillo desciende sobre lino marfil con un acento azul marino; una mano entra, el anillo queda en el dedo y la mano reposa. Sobre el último plano se añade el logotipo oficial en posproducción.

Higgsfield · Video · MAGI-2 · 16:9 · 1080p · 8 s · sonido apagado · enhance prompt apagado · **20 créditos**.
Fotograma inicial: último fotograma exacto del clip 4. Sin fotograma final.

```text
16:9. ONE CONTINUOUS SHOT, NO CUTS, ONE FLOWING CAMERA MOVE. Start exactly on the start frame. Real footage from a real cinema camera, a fine-jewellery film, gentle slow motion. The gold ring floats in soft ivory light, exactly as in the start frame. CAMERA: one smooth, unbroken move, no zoom. 0 to 2 s: the ring turns slowly a quarter turn in the air and drifts gently downward; below it, soft folds of ivory linen come into view, with the edge of a deep navy blue cloth lying across the lower corner, and warm late-afternoon sunlight from the upper right warms the ivory light. 2 to 4.5 s: a woman's slender hand with warm brown skin enters gently from the right side of the frame, palm down, fingers relaxed and extended toward the left, and her ring finger slides through the floating ring, which settles at the base of the finger exactly where a ring is worn, centre stone facing up. 4.5 to 8 s: her hand lowers slowly and comes to rest on the ivory linen, fingers softly curved; the camera eases back and settles into a calm close-up of the hand wearing the ring, the ring just above the centre of the frame; the centre stone throws one soft sparkle in the warm sun. Hold calmly to the last frame. LOCK: exactly one ring, exactly the design in the start frame: very slim polished yellow gold band, four-prong basket, one round clear centre stone, one small baguette stone on each side, one row of tiny pave stones on each shoulder; it never changes shape or size. The hand: natural skin with fine real texture and soft creases, short neat natural nails, no other rings, no bracelet, five fingers. Warm golden sunlight, soft creamy whites, deep navy accent, rich gold, gentle contrast, fine grain. NEGATIVE: no cut, no dissolve, no crossfade, no fade, no jump to a different place, no zoom, no face, no second hand, no extra fingers, no second ring, no extra stones, no halo, no ring changing shape, no other jewellery, no glossy plastic skin, no text, no logo.
```

## Unión y revisión

1. `herramientas/ultimo_fotograma.sh clipN.mp4 clipN+1_inicio.png` después de cada clip.
2. `herramientas/revisar_uniones.sh uniones clip1.mp4 … clip5.mp4`: guarda tiras con los fotogramas de cada unión y mide su parecido (SSIM > 0.95 esperado).
3. `herramientas/ensamblar.sh pelicula.mp4 clip1.mp4 … clip5.mp4 marca/Logotipo-Diflor_transparente-1600.png 2.5`: quita el primer fotograma de los clips 2 a 5, exporta 1920×1080 a 24 fps y añade el logotipo oficial al final.
4. Comparar el anillo sobre la mano y en el cierre con las fotos de `referencias-anillo/originales/`.
5. `herramientas/extraer_fotogramas.sh pelicula.mp4 12` para pasar la película a la landing.

Todos los scripts están probados con la animática provisional (resultado: 1920×1080, 24 fps, 764 fotogramas, 31.8 s).
