# PROMPT PARA AGENTE DE GOOGLE FLOW (COPIAR Y PEGAR COMPLETO)

Actúa como un agente autónomo en **Google Flow**. Tu objetivo es generar y descargar automáticamente todas las imágenes de la cola de tareas de abajo usando el modelo **Nano Banana 2.1**, respetando estrictamente cada parámetro (`FILENAME`, `MODE`, `REFERENCE_IMAGE`, `ASPECT_RATIO`, `MODEL`) y manteniendo la coherencia visual entre sprites.

### Reglas obligatorias de ejecución:
1. Abre **Google Flow** y selecciona el modelo **Nano Banana 2.1**.
2. Ejecuta las tareas **en orden numérico** (`Tarea 01` a `Tarea 33`; las tareas `34` a `36` son opcionales si ya existen los fondos).
3. En cada tarea con `MODE: GENERATE_MASTER`:
   - No adjuntes ninguna imagen de referencia.
   - Configura el `ASPECT_RATIO` indicado (`2:3` para personajes, `16:9` para escenarios).
   - Pega **exactamente** el texto del bloque `PROMPT`.
   - Descarga/guarda la imagen resultante con el nombre exacto de `FILENAME`.
4. En cada tarea con `MODE: VARIATION_WITH_REFERENCE`:
   - **Adjunta obligatoriamente** la imagen indicada en `REFERENCE_IMAGE` (el *Master* del personaje) como imagen de referencia/ingrediente en Google Flow.
   - Nunca uses una variación como referencia para otra variación; usa siempre el `REFERENCE_IMAGE` maestro.
   - Configura el `ASPECT_RATIO` en `2:3`, pega **exactamente** el texto del bloque `PROMPT`, genera y guarda la imagen con el nombre exacto de `FILENAME`.
5. No modifiques los prompts, no agregues texto sobre las imágenes y verifica al final que los 33 archivos de personajes tengan su nombre exacto (`michael_neutral.png`, etc.).

---

## Cola de Tareas — Personajes (33 Sprites, Formato `2:3`)

---

### Personaje 1: Michael (Protagonista)

#### Tarea 01 — `michael_neutral.png` (MASTER)
- **FILENAME:** `michael_neutral.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel character sprite illustration, high-budget modern psychological thriller anime style, crisp uniform dark-brown/black lineart, smooth cel-shading with subtle soft gradient shadows. Medium-long portrait from mid-thighs up, centered upright posture, slight 3/4 front-facing angle, generous headroom above the head. A 25-year-old young male psychiatrist with a calm, charismatic, and professional aura. He has neat jet-black short hair with soft parted bangs slightly framing his forehead, sharp yet gentle dark slate-blue anime eyes with crisp specular highlights, fair skin, and very subtle clean stubble along the jawline. He wears an open crisp white medical lab coat over a tailored dark charcoal dress shirt, a neatly knotted deep navy necktie, dark slate trousers, and a small rectangular hospital ID badge clipped to the left breast pocket of his lab coat, holding a dark wooden clipboard tucked calmly against his left side. Facial expression: calm composed neutral expression, relaxed eyebrows, soft reassuring closed-mouth slight smile, looking directly toward the viewer. Soft diffused key light from upper-left with subtle cool rim light, completely flat pure solid white #FFFFFF background, zero background gradients, zero cast shadows on the background, no text, no watermarks.
```

#### Tarea 02 — `michael_pensativo.png`
- **FILENAME:** `michael_pensativo.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `michael_neutral.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Michael, preserve 100% of his exact facial structure, jet-black hairstyle, dark slate-blue eyes, white medical lab coat, dark charcoal dress shirt, navy necktie, ID badge, wooden clipboard, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY his expression and subtle hand pose: thoughtful analytical expression, slightly furrowed eyebrows, his right hand raised with fingers lightly resting near his chin in contemplation, gaze shifted slightly to the side as if analyzing a patient's file, composed closed mouth. Zero background shadows, no text.
```

#### Tarea 03 — `michael_sorprendido.png`
- **FILENAME:** `michael_sorprendido.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `michael_neutral.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Michael, preserve 100% of his exact facial structure, jet-black hairstyle, dark slate-blue eyes, white medical lab coat, dark charcoal dress shirt, navy necktie, ID badge, wooden clipboard, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY his expression and subtle posture: mildly surprised alert expression, widened anime eyes with smaller pupils, raised eyebrows, slightly parted lips, subtle backward tension in his shoulders as if caught off guard by an unexpected confession. Zero background shadows, no text.
```

#### Tarea 04 — `michael_amable.png`
- **FILENAME:** `michael_amable.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `michael_neutral.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Michael, preserve 100% of his exact facial structure, jet-black hairstyle, dark slate-blue eyes, white medical lab coat, dark charcoal dress shirt, navy necktie, ID badge, wooden clipboard, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY his expression and posture: warm empathetic approachable smile, softly curved gentle eyes, relaxed eyebrows, slight welcoming incline of the head toward the viewer conveying trust and professionalism. Zero background shadows, no text.
```

---

### Personaje 2: Jude (Paciente 1)

#### Tarea 05 — `jude_arrogante.png` (MASTER)
- **FILENAME:** `jude_arrogante.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel character sprite illustration, high-budget modern psychological thriller anime style, crisp uniform dark-brown/black lineart, smooth cel-shading with subtle soft gradient shadows. Medium-long portrait from mid-thighs up, centered upright haughty posture, slight 3/4 front-facing angle, generous headroom above the head. A 35-year-old aristocratic woman with a proud, intimidating, and arrogant aura. She has sleek blue-black hair pulled back tightly into an elegant high bun with two sharp slender strands framing her cheeks, narrow sharp golden-amber anime eyes with cold specular highlights, high cheekbones, pale porcelain skin, and muted dark-wine lipstick. She wears an elegant dark burgundy turtleneck loungewear top layered under a tailored charcoal-grey hospital cardigan draped neatly over her shoulders and arms, paired with dark fitted trousers, arms crossed confidently across her waist. Facial expression: smug arrogant smirk, chin slightly raised, half-lidded condescending eyes looking down at the viewer. Soft diffused key light from upper-left with subtle cool rim light, completely flat pure solid white #FFFFFF background, zero background gradients, zero cast shadows on the background, no text, no watermarks.
```

#### Tarea 06 — `jude_molesta.png`
- **FILENAME:** `jude_molesta.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `jude_arrogante.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Jude, preserve 100% of her exact facial features, blue-black high bun hairstyle, golden-amber eyes, dark burgundy turtleneck, charcoal-grey hospital cardigan, crossed-arms posture, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression: annoyed irritated expression, sharply furrowed eyebrows, tense clenched jaw, cold piercing glare directed straight at the viewer, thin displeased frown. Zero background shadows, no text.
```

#### Tarea 07 — `jude_despectiva.png`
- **FILENAME:** `jude_despectiva.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `jude_arrogante.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Jude, preserve 100% of her exact facial features, blue-black high bun hairstyle, golden-amber eyes, dark burgundy turtleneck, charcoal-grey hospital cardigan, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression and subtle head tilt: dismissive contemptuous expression, head tilted slightly away while glancing sideways down her nose, one eyebrow subtly raised, faint disdainful sneer at the corner of her lips. Zero background shadows, no text.
```

#### Tarea 08 — `jude_sorprendida.png`
- **FILENAME:** `jude_sorprendida.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `jude_arrogante.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Jude, preserve 100% of her exact facial features, blue-black high bun hairstyle, golden-amber eyes, dark burgundy turtleneck, charcoal-grey hospital cardigan, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression: guarded surprised expression, sharp eyes widened briefly as her composed mask slips, eyebrows lifted slightly, lips subtly parted in restrained disbelief while keeping her proud posture. Zero background shadows, no text.
```

---

### Personaje 3: Emma (Paciente 2)

#### Tarea 09 — `emma_timida.png` (MASTER)
- **FILENAME:** `emma_timida.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel character sprite illustration, high-budget modern psychological thriller anime style, crisp uniform dark-brown/black lineart, smooth cel-shading with subtle soft gradient shadows. Medium-long portrait from mid-thighs up, centered slightly hunched protective posture, slight 3/4 front-facing angle, generous headroom above the head. A 24-year-old shy and depressive young woman with a fragile, delicate build. She has messy long ash-brown hair falling loosely past her shoulders with uneven bangs partially shadowing one side of her face, large melancholic muted hazel-grey anime eyes, very pale skin with faint tired purplish-grey under-eye circles. She wears an oversized, worn muted slate-grey knit sweater with long sleeves partly covering her hands, paired with a simple dark charcoal skirt, her hands nervously clutching the fabric of her sleeves near her chest. Facial expression: shy timid expression, avoiding direct eye contact by glancing slightly downward and aside, small anxious closed mouth, eyebrows tilted gently upward in vulnerability. Soft diffused key light from upper-left with subtle cool rim light, completely flat pure solid white #FFFFFF background, zero background gradients, zero cast shadows on the background, no text, no watermarks.
```

#### Tarea 10 — `emma_triste.png`
- **FILENAME:** `emma_triste.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `emma_timida.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Emma, preserve 100% of her exact facial structure, messy long ash-brown hair, muted hazel-grey eyes, pale skin with faint under-eye circles, oversized slate-grey knit sweater, dark skirt, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression: deeply sad melancholic expression, glassy watery downcast anime eyes glistening softly, eyebrows knitted in quiet sorrow, trembling subtle downward frown, shoulders slightly drooped. Zero background shadows, no text.
```

#### Tarea 11 — `emma_nerviosa.png`
- **FILENAME:** `emma_nerviosa.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `emma_timida.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Emma, preserve 100% of her exact facial structure, messy long ash-brown hair, muted hazel-grey eyes, pale skin with faint under-eye circles, oversized slate-grey knit sweater, dark skirt, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression and subtle tension: anxious fearful nervous expression, wide startled eyes with slightly contracted pupils, raised worried eyebrows, gently biting her lower lip, hands gripping her sweater sleeves tighter against her chest. Zero background shadows, no text.
```

#### Tarea 12 — `emma_aliviada.png`
- **FILENAME:** `emma_aliviada.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `emma_timida.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Emma, preserve 100% of her exact facial structure, messy long ash-brown hair, muted hazel-grey eyes, pale skin with faint under-eye circles, oversized slate-grey knit sweater, dark skirt, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression: soft relieved vulnerable faint smile, relaxed eyebrows, gentle warm gaze looking timidly toward the viewer, slight relaxation in her shoulders while keeping her modest shy demeanor. Zero background shadows, no text.
```

---

### Personaje 4: Ruddy (Paciente 3)

#### Tarea 13 — `ruddy_tensa.png` (MASTER)
- **FILENAME:** `ruddy_tensa.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel character sprite illustration, high-budget modern psychological thriller anime style, crisp uniform dark-brown/black lineart, smooth cel-shading with subtle soft gradient shadows. Medium-long portrait from mid-thighs up, centered tense restless posture, slight 3/4 front-facing angle, generous headroom above the head. A 26-year-old impulsive and temperamental woman radiating intense restless energy. She has tousled, layered copper-red medium-length hair with rebellious spiky strands, sharp piercing emerald-green anime eyes, fair skin with faint freckles across her nose bridge. She wears a slightly rumpled muted olive-green hospital zip-up hoodie left partially unzipped over a plain dark grey t-shirt, with the sleeves pushed up to her forearms, paired with dark utility pants, her fingers fidgeting tensely near her waist. Facial expression: tense guarded restless expression, sharply narrowed eyes, furrowed brows, tightly pressed lips and clenched jaw. Soft diffused key light from upper-left with subtle cool rim light, completely flat pure solid white #FFFFFF background, zero background gradients, zero cast shadows on the background, no text, no watermarks.
```

#### Tarea 14 — `ruddy_enojada.png`
- **FILENAME:** `ruddy_enojada.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `ruddy_tensa.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Ruddy, preserve 100% of her exact facial structure, tousled copper-red medium hair, emerald-green eyes, faint nose freckles, olive-green hospital hoodie over dark grey t-shirt, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression and subtle gesture: furious angry temperamental expression, fierce glaring eyes, deeply angled angry eyebrows, open shouting or scowling mouth showing tension, one hand clenched into a tight fist near her chest. Zero background shadows, no text.
```

#### Tarea 15 — `ruddy_impaciente.png`
- **FILENAME:** `ruddy_impaciente.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `ruddy_tensa.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Ruddy, preserve 100% of her exact facial structure, tousled copper-red medium hair, emerald-green eyes, faint nose freckles, olive-green hospital hoodie over dark grey t-shirt, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression and hand pose: impatient compulsive frustrated expression, irritated side-glance with narrowed eyes, raised hand near her mouth lightly biting her thumbnail in nervous agitation. Zero background shadows, no text.
```

#### Tarea 16 — `ruddy_sorprendida.png`
- **FILENAME:** `ruddy_sorprendida.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `ruddy_tensa.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Ruddy, preserve 100% of her exact facial structure, tousled copper-red medium hair, emerald-green eyes, faint nose freckles, olive-green hospital hoodie over dark grey t-shirt, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression: startled surprised expression, wide emerald-green eyes, eyebrows raised abruptly, parted lips, sudden frozen pause in her tense posture. Zero background shadows, no text.
```

---

### Personaje 5: Lisbeth (Paciente 4)

#### Tarea 17 — `lisbeth_neutral.png` (MASTER)
- **FILENAME:** `lisbeth_neutral.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel character sprite illustration, high-budget modern psychological thriller anime style, crisp uniform dark-brown/black lineart, smooth cel-shading with subtle soft gradient shadows. Medium-long portrait from mid-thighs up, centered perfectly poised motionless posture, slight 3/4 front-facing angle, generous headroom above the head. A 20-year-old quiet young woman with delicate, serene, doll-like anime features. She has long, immaculate straight jet-black hair with neat blunt-cut bangs and side-locks framing her pale porcelain face, large calm pale violet-grey anime eyes with steady unblinking highlights. She wears a crisp, neatly buttoned pale ice-blue hospital dress-shirt with a clean white Peter Pan collar and buttoned cuffs, standing still with both hands clasped politely in front of her waist. Facial expression: blank serene neutral expression, completely relaxed unreadable face, calm steady gaze fixed on the viewer. Soft diffused key light from upper-left with subtle cool rim light, completely flat pure solid white #FFFFFF background, zero background gradients, zero cast shadows on the background, no text, no watermarks.
```

#### Tarea 18 — `lisbeth_amable.png`
- **FILENAME:** `lisbeth_amable.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `lisbeth_neutral.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Lisbeth, preserve 100% of her exact facial structure, straight jet-black hair with blunt bangs, pale violet-grey eyes, pale ice-blue hospital dress-shirt with white collar, clasped hands posture, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression and subtle head tilt: eerily polite gentle smile, soft curved lips, calm unblinking eyes, slight graceful tilt of her head conveying strange unnatural kindness. Zero background shadows, no text.
```

#### Tarea 19 — `lisbeth_inquietante.png`
- **FILENAME:** `lisbeth_inquietante.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `lisbeth_neutral.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Lisbeth, preserve 100% of her exact facial structure, straight jet-black hair with blunt bangs, pale violet-grey eyes, pale ice-blue hospital dress-shirt with white collar, clasped hands posture, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression: uncanny unsettling subtle smile paired with cold hollow empty-looking eyes, minimal shading across the upper brow creating a subtle psychological-thriller chill while remaining completely calm. Zero background shadows, no text.
```

#### Tarea 20 — `lisbeth_pensativa.png`
- **FILENAME:** `lisbeth_pensativa.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `lisbeth_neutral.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Lisbeth, preserve 100% of her exact facial structure, straight jet-black hair with blunt bangs, pale violet-grey eyes, pale ice-blue hospital dress-shirt with white collar, clasped hands posture, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression and gaze direction: quiet pensive distant expression, eyes gazing softly slightly off-camera into space, serene unreadable closed lips. Zero background shadows, no text.
```

---

### Personaje 6: Lanna (Paciente 5)

#### Tarea 21 — `lanna_impredecible.png` (MASTER)
- **FILENAME:** `lanna_impredecible.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel character sprite illustration, high-budget modern psychological thriller anime style, crisp uniform dark-brown/black lineart, smooth cel-shading with subtle soft gradient shadows. Medium-long portrait from mid-thighs up, centered dynamic asymmetric posture, slight 3/4 front-facing angle, generous headroom above the head. A 29-year-old frustrated bohemian artist woman with an eccentric, worn-out, unpredictable aura. She has disheveled dark brown hair with faded washed-out teal dyed tips tied up in a messy loose bun held by a wooden paintbrush, stray curls around her face, pronounced tired dark under-eye circles, and sharp expressive amber-gold anime eyes. She wears an oversized, unbuttoned worn cream artist shirt over a fitted black tank top and loose dark trousers, with realistic dry smudges of red and blue paint on her fingertips and shirt sleeves, one hand gesturing loosely near her collar. Facial expression: unpredictable lopsided crooked grin, wide eccentric eyes, head tilted playfully yet unnervingly to one side. Soft diffused key light from upper-left with subtle cool rim light, completely flat pure solid white #FFFFFF background, zero background gradients, zero cast shadows on the background, no text, no watermarks.
```

#### Tarea 22 — `lanna_frustrada.png`
- **FILENAME:** `lanna_frustrada.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `lanna_impredecible.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Lanna, preserve 100% of her exact facial structure, messy dark brown hair with faded teal tips and paintbrush in bun, under-eye circles, amber-gold eyes, paint-stained cream shirt over black tank top, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression and hand pose: frustrated agonized expression, clenched jaw, tightly furrowed eyebrows, one paint-stained hand running nervously through the loose hair at her temple in creative exhaustion. Zero background shadows, no text.
```

#### Tarea 23 — `lanna_euforica.png`
- **FILENAME:** `lanna_euforica.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `lanna_impredecible.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Lanna, preserve 100% of her exact facial structure, messy dark brown hair with faded teal tips and paintbrush in bun, under-eye circles, amber-gold eyes, paint-stained cream shirt over black tank top, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression and gesture: manic euphoric wide open smile, bright dilated excited eyes, raised eyebrows, animated expressive hand gesture as if struck by sudden feverish inspiration. Zero background shadows, no text.
```

#### Tarea 24 — `lanna_decaida.png`
- **FILENAME:** `lanna_decaida.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `lanna_impredecible.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Lanna, preserve 100% of her exact facial structure, messy dark brown hair with faded teal tips and paintbrush in bun, under-eye circles, amber-gold eyes, paint-stained cream shirt over black tank top, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression and posture: exhausted hollow drained expression, heavy half-closed drooping eyelids, slumped weary shoulders, pale parted lips devoid of energy. Zero background shadows, no text.
```

---

### Personaje 7: Hermana Nathaly (Directora del hospital)

#### Tarea 25 — `nathaly_estricta.png` (MASTER)
- **FILENAME:** `nathaly_estricta.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel character sprite illustration, high-budget modern psychological thriller anime style, crisp uniform dark-brown/black lineart, smooth cel-shading with subtle soft gradient shadows. Medium-long portrait from mid-thighs up, centered rigid authoritative posture, slight 3/4 front-facing angle, generous headroom above the veil. A 49-year-old strict Catholic nun and psychiatric hospital director with an imposing dogmatic aura. She has a stern, angular mature anime face with subtle expression lines around her mouth and brow, and sharp piercing steel-grey eyes. She wears a traditional full black Catholic nun's habit with a crisp white wimple and black veil completely covering her hair, a prominent silver crucifix necklace resting over her chest, holding a thick dark leather-bound hospital ledger firmly against her forearm. Facial expression: stern uncompromising strict expression, tight-lipped downward frown, judgmental piercing stare directed straight at the viewer. Soft diffused key light from upper-left with subtle cool rim light, completely flat pure solid white #FFFFFF background, zero background gradients, zero cast shadows on the background, no text, no watermarks.
```

#### Tarea 26 — `nathaly_seria.png`
- **FILENAME:** `nathaly_seria.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `nathaly_estricta.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Sister Nathaly, preserve 100% of her exact mature facial features, steel-grey eyes, black and white Catholic nun habit, silver crucifix necklace, dark leather-bound ledger, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression: cold stoic serious expression, neutral firm closed mouth, composed unyielding gaze radiating quiet institutional authority. Zero background shadows, no text.
```

#### Tarea 27 — `nathaly_desaprobatoria.png`
- **FILENAME:** `nathaly_desaprobatoria.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `nathaly_estricta.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Sister Nathaly, preserve 100% of her exact mature facial features, steel-grey eyes, black and white Catholic nun habit, silver crucifix necklace, dark leather-bound ledger, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY her expression: harsh disapproving scowl, one eyebrow raised critically, narrowed cold eyes, subtly tightened lips expressing moral condemnation. Zero background shadows, no text.
```

---

### Personaje 8: Sr. Gonzales (Conserje)

#### Tarea 28 — `gonzales_amigable.png` (MASTER)
- **FILENAME:** `gonzales_amigable.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel character sprite illustration, high-budget modern psychological thriller anime style, crisp uniform dark-brown/black lineart, smooth cel-shading with subtle soft gradient shadows. Medium-long portrait from mid-thighs up, centered relaxed sturdy posture, slight 3/4 front-facing angle, generous headroom above the head. A 52-year-old friendly and resilient hospital janitor man with a warm, grounded aura. He has a sturdy build, short neatly trimmed salt-and-pepper graying hair, a tidy graying mustache, weathered tanned-fair skin with gentle laugh lines, and kind warm brown anime eyes. He wears a dark navy-blue utility janitor jumpsuit with sleeves rolled to the mid-forearms, a small name patch on the chest, and a dark belt carrying a heavy ring of brass and silver keys at his hip, one hand resting casually on a wooden mop handle beside him. Facial expression: warm welcoming friendly expression, gentle crinkles around the eyes, approachable soft smile. Soft diffused key light from upper-left with subtle cool rim light, completely flat pure solid white #FFFFFF background, zero background gradients, zero cast shadows on the background, no text, no watermarks.
```

#### Tarea 29 — `gonzales_sonriendo.png`
- **FILENAME:** `gonzales_sonriendo.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `gonzales_amigable.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Mr. Gonzales, preserve 100% of his exact facial features, graying hair, tidy mustache, dark navy janitor jumpsuit, key ring on belt, wooden mop handle, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY his expression: genuine hearty reassuring smile, cheerful crinkled kind eyes, warm optimistic demeanor. Zero background shadows, no text.
```

#### Tarea 30 — `gonzales_resignado.png`
- **FILENAME:** `gonzales_resignado.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `gonzales_amigable.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of Mr. Gonzales, preserve 100% of his exact facial features, graying hair, tidy mustache, dark navy janitor jumpsuit, key ring on belt, wooden mop handle, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY his expression and subtle shoulder pose: resilient tired wry smile, patient knowing look in his eyes, slight weary shrug of one shoulder as someone used to hospital chaos. Zero background shadows, no text.
```

---

### Personaje 9: William (Paciente secundario)

#### Tarea 31 — `william_extrano.png` (MASTER)
- **FILENAME:** `william_extrano.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel character sprite illustration, high-budget modern psychological thriller anime style, crisp uniform dark-brown/black lineart, smooth cel-shading with subtle soft gradient shadows. Medium-long portrait from mid-thighs up, centered slightly hunched tense posture, slight 3/4 front-facing angle, generous headroom above the head. A 28-year-old gaunt, pale male psychiatric patient with an eerie, unsettled aura. He has messy disheveled dark brown-black hair hanging unevenly over his forehead, sunken sleepless eyes with deep dark under-eye shadows, and sharp pale-brown anime eyes with small intense pupils. He wears a rumpled, faded pale blue-grey hospital patient gown tied loosely over light hospital trousers, with a white hospital wristband on his wrist, tense thin fingers slightly curled near his sides. Facial expression: bizarre unfocused stare, slight eerie twitching smile at one corner of his lips, head tilted unnaturally to the side. Soft diffused key light from upper-left with subtle cool rim light, completely flat pure solid white #FFFFFF background, zero background gradients, zero cast shadows on the background, no text, no watermarks.
```

#### Tarea 32 — `william_alterado.png`
- **FILENAME:** `william_alterado.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `william_extrano.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of William, preserve 100% of his exact gaunt facial structure, disheveled dark hair, deep under-eye shadows, faded pale blue-grey hospital gown, white wristband, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY his expression and hand pose: agitated psychotic panic expression, wide frantic eyes with tiny contracted pupils, clenched teeth, both tense hands raised clutching the sides of his head. Zero background shadows, no text.
```

#### Tarea 33 — `william_susurrando.png`
- **FILENAME:** `william_susurrando.png`
- **MODE:** `VARIATION_WITH_REFERENCE`
- **REFERENCE_IMAGE:** `william_extrano.png`
- **ASPECT_RATIO:** `2:3`
- **MODEL:** `Nano Banana 2.1`
```text
Using the attached reference character sprite of William, preserve 100% of his exact gaunt facial structure, disheveled dark hair, deep under-eye shadows, faded pale blue-grey hospital gown, white wristband, 2D anime cel-shaded lineart style, mid-thighs-up centered 3/4 framing, lighting, and flat pure solid white #FFFFFF background. Modify ONLY his expression and subtle lean: secretive paranoid whispering expression, leaning slightly forward toward the viewer, darting suspicious eyes glancing sideways, one hand raised near his mouth as if sharing a forbidden secret. Zero background shadows, no text.
```

---

## Cola de Tareas — Escenarios (3 Fondos, Formato `16:9` — Opcional si ya existen)

#### Tarea 34 — `bg_casa.png`
- **FILENAME:** `bg_casa.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `16:9`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel background art, high-budget psychological thriller anime aesthetic, clean detailed architectural illustration with soft atmospheric lighting, 16:9 widescreen composition. Interior of a young psychiatrist's modest, neat apartment at early dawn. A tidy dark-wood desk in the foreground-left with stacked psychiatry textbooks, an open notebook, and a ceramic coffee mug; a coat rack near the apartment door holding a white medical coat; soft cool pale-blue morning sunlight filtering through half-open window blinds, casting gentle diagonal light beams across the quiet slightly melancholic room. Muted desaturated cinematic color palette, no characters, no people, no text, no watermarks.
```

#### Tarea 35 — `bg_pasillo.png`
- **FILENAME:** `bg_pasillo.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `16:9`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel background art, high-budget psychological thriller anime aesthetic, clean detailed architectural illustration with moody cinematic lighting, 16:9 widescreen composition. Long eerie corridor of an old run-down psychiatric hospital with a dark reputation. Peeling muted sage-green and dirty grey plaster walls, flickering cold overhead fluorescent tube lights casting harsh pale shadows along a scuffed linoleum tiled floor, heavy locked wooden doors with numbered metal plates along both sides, a small discreet wooden crucifix mounted on the far wall. Oppressive ominous psychological thriller atmosphere, muted desaturated tones, no characters, no people, no text, no watermarks.
```

#### Tarea 36 — `bg_consultorio.png`
- **FILENAME:** `bg_consultorio.png`
- **MODE:** `GENERATE_MASTER`
- **REFERENCE_IMAGE:** `NONE`
- **ASPECT_RATIO:** `16:9`
- **MODEL:** `Nano Banana 2.1`
```text
2D Japanese anime visual novel background art, high-budget psychological thriller anime aesthetic, clean detailed architectural illustration with moody chiaroscuro lighting, 16:9 widescreen composition. Interior of a sober, dimly lit psychiatric consultation office. A dark mahogany desk with an open medical dossier, a pen, and a warm amber desk lamp glowing softly against the shadows; a worn dark-brown leather armchair opposite the desk for patients; tall bookshelves filled with clinical binders and medical volumes; a tall shuttered window with subtle security bars letting in faint cool overcast daylight. Intimate tense atmosphere contrasting warm lamp glow and cool shadows, no characters, no people, no text, no watermarks.
```
