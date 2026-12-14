---
name: image
license: CC-BY-4.0 (attribution required — Serge Shima, github.com/smixs/visual-skills)
description: >
  Image prompts, Style Roulette and reference style extraction. Use when the entire message
  is "рандом" or "random" (new visual style), "экстракт" or "extract" (reference style),
  even without a subject or attachment. Also use for "random style", "surprise me with a look",
  "match this reference", "нарисуй", "сгенерируй картинку", "промпт для картинки" or "image prompt"
  for Nano Banana (nb, NB3, NB2.1, NB2, NB2 Lite, NBP)
  and GPT Image (gpt-image-2.6 and gpt-image-2.5 Flare/Sunburst). Covers image-to-prompt, style transfer, edit/colorize,
  blog covers, slides, posters, product shots, UI mockups, storyboards, character sheets,
  multi-panel grids, transparent PNG cutouts, layer decomposition, parallax, editable SVG, animated GIFs,
  markup and mask edits, 8K upscaling, segmentation masks, depth maps, 3D surface normals,
  ecommerce product photography, fashion editorial, food/beverage ads and cinematic portraits. Do NOT use for
  video prompts, 3D models or non-visual uses of these words.
---

# Image Prompting — Nano Banana & GPT Image

This skill writes image prompts. It does not generate images. The output is: model name + model-specific settings (`quality` / `complexity` / `thinking` / `background` / `output_format` / `task` / `size` / `aspect_ratio`) + the prompt itself.

The body of this SKILL.md is intentionally thin so you cannot fake a result by reading it alone. The actual rules — what each model family and version rewards, what it punishes, how to phrase a 5-slot template, when to tune `complexity` vs. `quality`, when to use layer decomposition, SVG/GIF output, markup/hard masks, or RGB perception contracts — live only in the reference files.

## Route first — is this actually an image-prompt task?

- **Motion, clips, montage** (Seedance, Kling, Veo, any image-to-video): use the sibling `video` skill. This skill's storyboard, keyframe, and parallax-layer outputs feed it. *(Short 2–16 frame looping GIFs belong here via GPT Image 2.6.)*
- **No idea or script yet** (user wants a concept or an ad scenario, not a picture): if the `creative-director` skill is installed, start there — it develops ideas and scripts for commercials and beyond ([github.com/smixs/creative-director-skill](https://github.com/smixs/creative-director-skill)).
- **A concrete image, layered asset, SVG, looping GIF, or dense perception map is needed** — this skill. Continue below.

## Choose a visual direction

Treat these words as commands on their own or in an image brief. Skip this section for ordinary prompts and edits with a specified look.

| Request | Action |
|---|---|
| `random` / `рандом`, or a request for a surprise visual style | Follow [Style Roulette](references/style-roulette.md) and run the bundled [script](scripts/style-roulette.py). With no subject, return the drawn style and a reusable `{SUBJECT}` prompt. |
| `extract` / `экстракт`, or a request to match a reference | Use [Vision & Taste Decomposer](references/vision-decomposer.md). Use the supplied image or link. If none is available, ask for it and pause extraction. |
| Both commands | Extract first. Preserve the reference’s signature and explicit constraints. Randomize only the properties the user leaves open. |

Continue with the model reading order before writing the prompt. Keep the same direction across a series unless the user asks for alternatives.

---

# Reading order

Each model family and version has its own syntax and capabilities; common rules applied without it give generic results. Read in this order before writing a prompt:

### Step 1 — always read first → [models.md](references/models.md)

Pick both the **family** and the **exact tier**:
- **Nano Banana family:** `NB3` (primary default + exclusive layers/alpha/SVG/8K/perception), `NB2.1` (lower-cost everyday & strong stylization up to 4K), `NB2` (only tier with `0.5K` drafts), `NB2 Lite` (fast 1K drafts), `NBP` (interleaved text+images, 3 dedicated style refs).
- **GPT Image family:** `GPT Image 2.6` (`Flare` for speed, `Sunburst` for detail — adds `complexity`, native `svg`, looping `gif`, and markup edits on Image API), `GPT Image 2.5` (`Flare` / `Sunburst` — required when using Responses API or Batch API), plus legacy `gpt-image-2` notes.

If the user named a specific model or version — respect it and proceed with that version's rules. If not — pick using the table in `models.md`, then state your choice in the output header.

### Step 2 — read **one** model file (the family you picked)

- **Nano Banana (`NB3` / `NB2.1` / `NB2` / `NB2 Lite` / `NBP`)** → [nano-banana.md](references/nano-banana.md)
  Full lineup comparison and per-version rules. Narrative scene prose + Photographer's Brief (optics work on NB3; NB2 ignores lens numbers). Four NB3 habits (Keep Clause, Unambiguous Target, Dual-Reinforce Modes, Branch 1–2 hops & Upscale last). Extreme aspect ratios (`1:8`, `8:1`, `1:4`, `4:1`), resolutions `0.5K` (NB2) to `8K` (NB3) + custom `WIDTHxHEIGHT`, Thinking levels, Web + Image Search grounding, Video/PDF-to-image, up to 14 references, API limits.

- **GPT Image (`2.6` & `2.5` Flare / Sunburst)** → [gpt-image.md](references/gpt-image.md)
  5-slot template (Scene / Subject / Important Details / Use Case / Constraints). Anti-slop banned-words list. Separate `quality` (`low`–`max`) and `complexity` (`low` / `medium` / `high` on 2.6) levers. Native `svg` and looping `gif` (`2`–`16` frames) on 2.6. Markup-guided edits (transparent PNG overlay on 2.5 & 2.6) and two-column edit logic (Change / Preserve / Constraints). Size limits (multiples of 16, max 3:1, up to 4K `3840x2160`). Up to 16 reference images with explicit roles. When to stay on 2.5 (Responses API / Batch API).

Read the model file every time: the prompt syntax depends on it.

### Step 3 — always read after the model file → [golden-rules.md](references/golden-rules.md)

Universal rules that apply to both families: start with a verb, positive framing, hex colors, quote text, edit don't re-roll, one change per iteration, reference images, world-knowledge anchors.

### Step 4 — task-shaped reading (load only what matches the request)

Pick zero or more, depending on what the user asked for:

- **Transparent RGBA PNGs, 3–6 layer PNG decomposition, parallax layers, object cutouts, layered editable SVG (`svg_layering`), 3-tier precision masks (doodles / binary PNG mask), 3D packaging wrap, font specimen swap, or direct 2K/4K/8K upsampling** → [layers-and-assets.md](references/layers-and-assets.md). Nano Banana 3 production workflows.
- **Dense visual perception / computer vision maps** (zero-shot instance, semantic, referring/reasoning or box/point `[0, 1000]` segmentation masks; steerable monocular metric depth; camera-space 3D surface normals; occlusion removal; G-buffer relighting; 2.5D shader sheets) → [visual-perception.md](references/visual-perception.md). Nano Banana 3 RGB contracts + lossless PNG rules.
- Text in image, infographic, diagram, multilingual rendering → [text-rendering.md](references/text-rendering.md)
- Edit existing image (object removal, lighting swap, colorization, restoration, localization) → [editing.md](references/editing.md)
- Character continuity across multiple images / panels → [characters.md](references/characters.md)
- **The image must pass as a real photograph** (portrait, reportage, UGC, casting, product-in-hand) — or the user says the result "looks AI", "too glossy", "not like the reference" → [de-slop.md](references/de-slop.md). Model default priors, banned booster words, capture pipeline instead of adjectives, located imperfections.
- Presentation slides → [slides.md](references/slides.md)
- Sequential narrative (storyboard, comic, panel sequence) → [storyboards.md](references/storyboards.md)
- Sketch → final, wireframes, structural input → [structural.md](references/structural.md)
- 2D → 3D, floor plans, isometric → [dimensional.md](references/dimensional.md)
- **Vision analysis / taste extraction / image-to-prompt / style transfer from a reference image** → [vision-decomposer.md](references/vision-decomposer.md). Load this whenever the user attaches or links an image and asks to extract its visual taste (`Feels / Palette shares / Contrastive Rules / Signature / Avoid`), recreate, match, decompose, or transfer its style onto a new carrier without leaking source copy.
- **Multi-panel compositions** (grids, collages, storyboard sheets in ONE image) → [multi-panel.md](references/multi-panel.md). 9-cell TVC grids, 2x2 portrait grids, 3-panel campaign collages, 4x3 borderless grids, 6-frame cinematic sequences, before/after splits, 12-panel storyboard posters.
- **Industry pattern libraries** — proven prompt templates by vertical. Load the matching file:
  - E-commerce product shots → [patterns/ecommerce.md](references/patterns/ecommerce.md)
  - Fashion editorial campaigns → [patterns/fashion-editorial.md](references/patterns/fashion-editorial.md)
  - Food & beverage advertising → [patterns/food-beverage.md](references/patterns/food-beverage.md)
  - Cinematic portraits → [patterns/portrait-cinema.md](references/patterns/portrait-cinema.md)
  - Posters & illustration → [patterns/poster-illustration.md](references/patterns/poster-illustration.md). Also holds the Style DNA + Reject Checklist method — how to fix a strong visual style in four lines before generating and how to judge the returned image against it. Usable with any pattern in this list, not only posters.
  - Character design (turnarounds, expression sheets, outfit grids) → [patterns/character-design.md](references/patterns/character-design.md)
  - UI mockups & social media formats → [patterns/ui-social.md](references/patterns/ui-social.md)

### Step 5 — read for production language → [creative-direction.md](references/creative-direction.md)

Studio-quality vocabulary for lighting design, camera and hardware, color grading and film stock, materiality and texture. Read when you need precise terms beyond what `golden-rules.md` covers.

### Step 6 — read if structuring a complex prompt → [prompt-framework.md](references/prompt-framework.md)

Universal element checklist (subject, context, action, environment, camera, lighting, mood, materials, palette, format), detail modes (concise / standard / verbose / cinematic verbose), parameterized templates, output structure with parameters and exclusions.

---

# Output format

When you return the prompt, structure it like this (include only the optional settings relevant to the chosen model):

```
Model: <nano-banana-3 | nano-banana-2.1 | nano-banana-2 | nano-banana-2-lite | nano-banana-pro | gpt-image-2.6-flare | gpt-image-2.6-sunburst | gpt-image-2.5-flare | gpt-image-2.5-sunburst>
Quality: <low | medium | high | xhigh | max>               (GPT Image only)
Complexity: <low | medium | high>                          (GPT Image 2.6 only)
Thinking: <minimal | medium | high>                        (Nano Banana only; always-on for NBP)
Background: <auto | opaque | transparent>                  (when transparency or layers apply)
Output Format / MIME: <png | webp | jpeg | svg | gif>      (mandatory png for alpha/layers/masks/perception; svg/gif on GPT Image 2.6)
Task: <svg_layering | upscale>                             (NB3 dedicated modes only)
GIF: <frame_count (2-16), frame_duration_ms (default 200)> (GPT Image 2.6 GIF only)
Size / Ratio: <e.g. 2K 16:9, 1536x1024, 512x512, or omit ratio on NB3 upscale>

Prompt:
<the prompt text, ready to copy — omit completely for NB3 task: upscale>

Notes:
- <anything you inferred or assumed because the user did not specify, plus key API flags>
```

For edits, also include an explicit keep/preserve contract (mandatory for GPT Image, and end every Nano Banana edit with a Keep Clause):

```
Change: <one concrete thing>
Preserve: <face, pose, lighting, framing, geometry, ...>
Constraints: <no extra objects, no drift, ...>
```

---

# Final response style

Prefer: ready-to-copy prompts, hex colors, concrete materials, named compositions, model-specific syntax (5-slot for GPT Image, narrative prose + Keep Clause for Nano Banana, RGB contracts + lossless PNG for dense visual perception).

Avoid: tag soup ("cool, modern, 4k"), vague praise ("stunning, epic, masterpiece" — actively hurts GPT Image), negative framing ("no people, no cars" — invert to positive, except explicit exclusions/removals), external comparisons ("like Apple ad" — describe visual properties instead), `"checkerboard"` / `"white background"` in transparent PNG prompts, numerical lens specs in NB2/Lite prompts (works in NB3, ignored in NB2), or text/aspect-ratio on NB3 `task: "upscale"`.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
