---
name: image
license: CC-BY-4.0 (attribution required — Serge Shima, github.com/smixs/visual-skills)
description: >
  Image prompting skill for Nano Banana (NB3 / NB2.1 / NB2 Lite / NBP) and GPT Image 2.5 (Flare/Sunburst).
  Writes ready-to-use prompts with model/quality/thinking/size recommendations. Use when: "нарисуй",
  "сгенерируй картинку", "image prompt", "промпт для картинки", blog covers, slides, posters,
  product shots, UI mockups, storyboards, character sheets, edit/colorize, style transfer,
  vision analysis, image-to-prompt, nb, NB3, NB2, NBP, nano banana 3, gpt-image-2.5,
  multi-panel grids, transparent PNG cutouts, layer decomposition, parallax layers, editable SVG,
  hard mask editing, 8K upscaling, dense visual perception (segmentation masks, depth maps,
  3D surface normals), ecommerce product photography, fashion editorial, food/beverage ads,
  cinematic portraits. Do NOT use for: video (use video skill), 3D models, audio, non-image tasks.
---

# Image Prompting — Nano Banana 3 & GPT Image 2.5

This skill writes image prompts. It does not generate images. The output is: model name + quality / thinking / background / task / size / aspect ratio + the prompt itself.

The body of this SKILL.md is intentionally thin so you cannot fake a result by reading it alone. The actual rules — what the models reward, what they punish, how to phrase a 5-slot template, when to add `quality: high`, when to use layer decomposition, editable SVG, hard masks, or RGB perception contracts — live only in the reference files.

## Route first — is this actually an image-prompt task?

- **Motion, clips, montage** (Seedance, Kling, Veo, any image-to-video): use the sibling `video` skill. This skill's storyboard, keyframe, and parallax-layer outputs feed it.
- **No idea or script yet** (user wants a concept or an ad scenario, not a picture): if the `creative-director` skill is installed, start there — it develops ideas and scripts for commercials and beyond ([github.com/smixs/creative-director-skill](https://github.com/smixs/creative-director-skill)).
- **A concrete image, layered asset, SVG, or dense perception map is needed** — this skill. Continue below.

---

# Reading order

Each model has its own syntax; common rules applied without it give generic results. Read in this order before writing a prompt:

### Step 1 — always read first → [models.md](references/models.md)

Decide: **Nano Banana** (NB3 default, NB2.1 for lower-cost everyday runs, NB2 Lite for 1K drafts, NBP for interleaved stories/3 style refs) or **GPT Image 2.5** (Flare for speed, Sunburst for precision color/font control and 5-slot brand layouts). The choice changes the prompt syntax fundamentally — natural-language narrative + keep clause vs. labeled 5-slot template, thinking levels vs. `quality`, and exclusive NB3 features (layers, editable SVG, 8K upscale, dense visual perception, image grounding).

If the user named a model — confirm and proceed. If not — pick using the table in `models.md`, then state your choice in the output header.

### Step 2 — read **one** model file (the one you picked)

- **Nano Banana** → [nano-banana.md](references/nano-banana.md)
  NB3 (`gemini-nano-banana-3`) as primary default + NB2.1 / NB2 Lite / NBP lineup. Narrative scene formula + Photographer's Brief (NB3 understands camera/lens/film specs; NB2 ignored them). Four NB3 habits (Keep Clause, Unambiguous Target, Dual-Reinforce Modes, Branch 1–2 hops & Upscale last). Native 1K–8K + custom `WIDTHxHEIGHT`, extreme aspect ratios (`1:8`, `8:1`, `1:4`, `4:1`), Thinking levels (`minimal` / `medium` / `high`), Web + Image Search grounding, Video/PDF-to-image, up to 14 references, API rules.

- **GPT Image 2.5** → [gpt-image.md](references/gpt-image.md)
  5-slot template (Scene / Subject / Important Details / Use Case / Constraints). Anti-slop banned-words list. `quality: low / medium / high / xhigh / max` as a deliberate fidelity lever. Size constraints (multiples of 16, max 3:1, up to 4K 3840×2160). Two-column edit logic (Change / Preserve / Constraints). Up to 16 reference images with explicit roles.

Read the model file every time: the prompt syntax depends on it.

### Step 3 — always read after the model file → [golden-rules.md](references/golden-rules.md)

Universal rules that apply to both models: start with a verb, positive framing, hex colors, quote text, edit don't re-roll, one change per iteration, reference images.

### Step 4 — task-shaped reading (load only what matches the request)

Pick zero or more, depending on what the user asked for:

- **Transparent RGBA PNGs, layer decomposition (3–6 layers), parallax layers, object cutouts, editable layered SVG (`svg_layering`), 3-tier precision masks (doodles / binary PNG mask), 3D packaging wrap, font specimen swap, or direct 2K/4K/8K upsampling** → [layers-and-assets.md](references/layers-and-assets.md). Nano Banana 3 exclusive production workflows.
- **Dense visual perception / computer vision maps** (zero-shot instance, semantic, referring/reasoning or box/point `[0, 1000]` segmentation masks; steerable monocular metric depth; camera-space 3D surface normals; occlusion removal; G-buffer relighting; 2.5D shader sheets) → [visual-perception.md](references/visual-perception.md). Nano Banana 3 exclusive RGB contracts + lossless PNG rules.
- Text in image, infographic, diagram, multilingual rendering → [text-rendering.md](references/text-rendering.md)
- Edit existing image (object removal, lighting swap, colorization, restoration, localization) → [editing.md](references/editing.md)
- Character continuity across multiple images / panels → [characters.md](references/characters.md)
- **The image must pass as a real photograph** (portrait, reportage, UGC, casting, product-in-hand) — or the user says the result "looks AI", "too glossy", "not like the reference" → [de-slop.md](references/de-slop.md). Model default priors, banned booster words, capture pipeline instead of adjectives, located imperfections.
- Presentation slides → [slides.md](references/slides.md)
- Sequential narrative (storyboard, comic, panel sequence) → [storyboards.md](references/storyboards.md)
- Sketch → final, wireframes, structural input → [structural.md](references/structural.md)
- 2D → 3D, floor plans, isometric → [dimensional.md](references/dimensional.md)
- **Vision analysis / image-to-prompt / style transfer from a reference image** → [vision-decomposer.md](references/vision-decomposer.md). Load this whenever the user attaches an image and asks to recreate, match, decompose, or transfer its style.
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

When you return the prompt, structure it like this:

```
Model: <nano-banana-3 | nano-banana-2.1 | nano-banana-2-lite | nano-banana-pro | gpt-image-2.5-flare | gpt-image-2.5-sunburst>
Quality: <low | medium | high | xhigh | max>               (only for gpt-image-2.5)
Thinking: <minimal | medium | high>                        (only for nano-banana)
Background: <auto | opaque | transparent>                  (when transparency or layers apply)
Task: <svg_layering | upscale>                             (only for dedicated NB3 modes; omit for standard gen/edit/perception)
MIME: <image/png>                                          (mandatory for transparency, layers, masks, and visual perception)
Size / Ratio: <e.g. 2K 16:9, 1536×1024, or omit ratio on upscale>

Prompt:
<the prompt text, ready to copy — omit completely for task: upscale>

Notes:
- <anything you inferred or assumed because the user did not specify, plus API flags if needed>
```

For edits, also include an explicit keep/preserve contract (mandatory for gpt-image-2.5, and end every NB3 edit with a Keep Clause):

```
Change: <one concrete thing>
Preserve: <face, pose, lighting, framing, geometry, ...>
Constraints: <no extra objects, no drift, ...>
```

---

# Final response style

Prefer: ready-to-copy prompts, hex colors, concrete materials, named compositions, model-specific syntax (5-slot for GPT Image 2.5, narrative prose + Keep Clause for Nano Banana 3, RGB contracts + lossless PNG for dense visual perception).

Avoid: tag soup ("cool, modern, 4k"), vague praise ("stunning, epic, masterpiece" — actively hurts GPT Image 2.5), negative framing ("no people, no cars" — invert to positive, except explicit exclusions/removals), external comparisons ("like Apple ad" — describe visual properties instead), `"checkerboard"` / `"white background"` in transparent PNG prompts, or text/aspect-ratio on NB3 `task: "upscale"`.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
