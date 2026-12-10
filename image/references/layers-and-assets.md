# Nano Banana 3 — Layers, Alpha Transparency, Editable SVG & Precision Masks

Production reference for **Nano Banana 3** (`gemini-nano-banana-3`, released Dec 8, 2026). Sources: Google AI Studio & Google Cloud documentation, *The Ultimate Nano Banana 3 Prompting Guide* (Google Cloud, Dec 9, 2026), and `Get_Started_Nano_Banana.ipynb` from `google-gemini/cookbook`.

Read [nano-banana.md](nano-banana.md) first for the full family lineup and core prompting habits. Every capability in this file requires **`gemini-nano-banana-3`** on API version **`v1beta`** (`location="global"`); they are not available on 2nd-generation Nano Banana models (`NB2.1` / `NB2` / `NB2 Lite` / `NBP`).

## Contents

1. Native Alpha Transparency (RGBA PNG)
2. Layer Decomposition & Multi-Layer Generation (3–6 Layers)
3. Object Segmentation & Cutouts (Including Two-Image Red-Box Markup)
4. Editable Layered SVG (`task: "svg_layering"`)
5. Three-Tier Precision Editing Ladder (Prompt → Visual Markup → Hard Binary Mask)
6. Brand Control: 3D Packaging Wrap & Reference Font Matching
7. Direct Upsampling to 2K / 4K / 8K (`task: "upscale"`)
8. Troubleshooting & Quick Fixes

---

## 1. Native Alpha Transparency (RGBA PNG)

Generate real RGBA PNG assets with full-range alpha (including semi-transparent glass, smoke, and soft contact shadows) and edit existing RGBA PNGs without losing the alpha channel.

### API Configuration

| `response_format.background` (`imageConfig.background`) | Behavior | Default MIME (when unset) | Allowed `mime_type` |
|---|---|---|---|
| `"auto"` (default) | Chooses transparent or opaque from prompt and input alpha | `image/png` (transparent) or `image/jpeg` (opaque) | `image/png`, `image/jpeg`, or unset |
| `"transparent"` | Forces a transparent RGBA PNG background | `image/png` | `image/png` or unset (`image/jpeg` → **400 INVALID_ARGUMENT**) |
| `"opaque"` | Forces an opaque background even on RGBA inputs | `image/jpeg` | `image/png`, `image/jpeg`, or unset |

### Prompt Formula

```text
[Subject / sticker / extraction target], isolated on a transparent background.
[Border, margin, and edge rule]. [Shadow rule: zero drop shadow OR soft semi-transparent contact shadow].
[Interior cutouts / hidden-part reconstruction if applicable].
```

### Proven Examples

**Clean game icon / UI asset (zero halo):**
```text
A brass steampunk compass game icon with crisp silhouette edges, isolated on a transparent background. Zero white outline, zero outer glow, and zero drop shadow.
```

**Die-cut vinyl sticker:**
```text
Die-cut matte vinyl sticker for a cloud platform: circular Swiss-grid badge in electric cobalt (#1626C7) and white with a vermilion (#FF4D00) dot, reading "99.99% UPTIME" and "GLOBAL CLOUD", surrounded by a thick even white die-cut contour. Crisp edges, generous margin on all sides, isolated on a transparent background. No cast shadow.
```

**Semi-transparent glass + grounded contact shadow:**
```text
A cut-crystal whiskey goblet, semi-transparent in the alpha channel, isolated on a transparent background with a soft, semi-transparent contact shadow directly beneath the base.
```

**Ghost-mannequin apparel extraction:**
```text
Extract each apparel item from this candid street-style shot onto a transparent background, reconstructing hidden sections ghost-mannequin style with crisp edges and no cast shadow.
```

### Hard Rules for Clean Alpha

- **Dual-reinforce the mode:** set `background: "transparent"` in config AND write `"isolated on a transparent background"` in the prompt.
- **Banned backdrop words:** never write `"checkerboard"` (the model paints gray-and-white squares into RGB pixels), `"white background"`, `"black background"`, `"solid background"`, `"floor"`, or `"plinth"` — they conflict with transparency and cause light/dark edge fringes.
- **Call out interior holes:** explicitly specify `"keep space inside the mug handle transparent"`.
- **Alpha-preserving edits:** pass an existing RGBA PNG with `background: "transparent"` to recolor/relight/restyle while locking silhouette and alpha. Switch to `background: "opaque"` to drop the asset into a new scene.
- **Sprite-slicing gotcha:** empty areas may contain trace alpha pixels (`1`–`5`). Treat `alpha < 16` as empty when computing tight bounding boxes or slicing sprites, and inspect actual `min`/`max` alpha values rather than PNG color mode alone.

---

## 2. Layer Decomposition & Multi-Layer Generation (3–6 Layers)

A single request returns **3 to 6 full-canvas registered PNG layers** on identical coordinates:
- **`Layer 0`** — clean, fully inpainted opaque background with foreground elements removed.
- **`Layers 1..N`** — each foreground subject, prop, or graphic isolated on a full-canvas transparent RGBA PNG at its exact original position and scale.

Works in **both directions**: decompose an existing flat image/poster/photo OR generate a brand-new multi-layer parallax scene directly from text.

### Critical API Settings

- **`response_format.background`:** **OMIT or set `"auto"`!** Setting `"transparent"` forces transparency on `Layer 0` too.
- **`response_format.mime_type`:** `"image/png"` (keeps `Layer 0` lossless PNG instead of JPEG).
- **`response_format.aspect_ratio`:** must match the input image's exact aspect ratio to prevent coordinate drift.
- **`thinking_level`:** **`"high"`** — required to lock canvas coordinates; lower levels often return enlarged, re-centered cutouts. (`"medium"` at `2K` is acceptable only for simple 3-layer studio product scenes.)
- **Client timeout:** `>= 300s`. Collect all layers in z-order by iterating over `type == "image"` blocks in `interaction.steps` (`model_output`).

### Formula A — Decompose an Existing Poster, Photo, or Key Art

```text
Decompose this [ASPECT RATIO] [TYPE: poster / photo / game key art] into [3-6] separate full-canvas registered layers, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer):
Layer 1: clean, fully inpainted [BACKGROUND DESCRIPTION] with all foreground subjects and text removed;
Layer 2: transparent PNG of ONLY [MIDGROUND ELEMENT] with [HIDDEN PART BEHIND FOREGROUND] fully restored;
Layer 3: transparent PNG of ONLY [FOREGROUND SUBJECT] at its exact original position and size;
Layer 4: transparent PNG of ONLY [TYPOGRAPHY / CORNER METADATA] at its exact original position and size.
```

**Worked example (ad poster → reformat into 9:16, 1:1, and wide banners without regenerating):**
```text
Decompose this 16:9 poster into 4 aligned layers on the original canvas, keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer): Layer 1 clean inpainted warm plaster wall with the diagonal window shadow; Layer 2 transparent PNG of ONLY the giant bold "MOTION" headline with the hidden middle letters "O", "T", and "I" fully restored behind the shoe; Layer 3 transparent PNG of ONLY the floating sculptural running shoe; Layer 4 transparent PNG of the corner metadata text. Keep every layer at its exact original position and size.
```

**Worked example (2.5D depth parallax for games/animation):**
```text
Decompose this 16:9 adventure-game key art into 4 aligned depth layers for 2.5D parallax: Layer 1 clean inpainted golden sky, mountains, and valley with the bridge, traveler, and pine trees removed; Layer 2 transparent PNG of ONLY the ancient sandstone viaduct with the hidden stone arch behind the traveler reconstructed; Layer 3 transparent PNG of ONLY the traveler in the orange cloak and mossy cliff ledge; Layer 4 transparent PNG of ONLY the right-edge foreground pine tree and ferns. Keep exact original positions and scale.
```

### Formula B — Generate a New Multi-Layer Scene Directly From Text

```text
Generate a [STYLE] [ASPECT RATIO] [SCENE] directly as [3-6] separate full-canvas registered layers aligned to the exact same horizon and scale:
(1) [DISTANT BACKGROUND] as an opaque background,
(2) [MIDGROUND ELEMENTS] isolated on a transparent background, and
(3) [FOREGROUND ELEMENTS] on a transparent background.
```

### Compositing Rules

1. **Name every group explicitly.** Any unnamed object stays baked into `Layer 0`. Group small linked props (`"traveler and mossy cliff ledge as one layer"`).
2. **Explicitly request hidden-area reconstruction.** Phrases like `"with the hidden middle letters 'O', 'T', 'I' fully restored behind the shoe"` prevent occlusion holes.
3. **Byte-exact untouched background:** NB3 regenerates `Layer 0` across the whole frame. If untouched pixels outside removed objects must stay byte-exact, keep the original photo and blend `Layer 0` only inside a dilated mask of the foreground layers.
4. **Live editable text:** raster layer decomposition outputs PNGs, not vector text. For live editable typography, use `task: "svg_layering"` (Section 4) or omit text from foreground layers and typeset it in HTML/Figma.

---

## 3. Object Segmentation & Cutouts

Extract one or more subjects onto clean transparent RGBA PNGs while preserving hair, fur, foliage, and glass. Requires `background: "transparent"` and `mime_type: "image/png"`.

### Three Modes

1. **Single object in-place (for re-compositing):**
```text
Segment and extract only [TARGET OBJECT] onto a transparent background. Keep it at its original canvas position, scale, lighting, and edge detail. Remove the background and ground shadows.
```

2. **Single object centered (catalog / e-commerce / icon):**
```text
Segment and extract only [TARGET OBJECT] onto a transparent background. Center the isolated object on the canvas with even transparent margins and preserve all fine details. No cast shadow.
```

3. **Multiple objects in one call** (`background: "transparent"` + `thinking_level: "high"` + `timeout >= 300s`):
```text
Extract these 3 objects into 3 separate centered transparent RGBA cutouts:
(1) [OBJECT 1],
(2) [OBJECT 2], and
(3) [OBJECT 3].
Remove the [BACKGROUND SURFACE] and any loose debris.
```

### Two-Image Red-Box Markup Trick (Zero Ink Bleed!)

In crowded scenes (five bottles on a shelf, rows of chairs), text alone picks the wrong item — while drawing directly on a single input risks red pixels bleeding onto cutout edges ("ink persistence").

**Two-input pattern:**
1. Draw a bold red box around the target on a copy of the image.
2. Send **both** inputs: `Image 1` = clean original, `Image 2` = marked copy.
3. Prompt:
```text
Image 1 is the clean original photo. Image 2 draws a red box around the target object. Extract only the object marked inside the red box from Image 1 onto a clean transparent background with zero red outline.
```

---

## 4. Editable Layered SVG (`task: "svg_layering"`)

Generates a self-contained editable `image/svg+xml` (live `<text>` elements, named `<g>` layer groups, vector paths for flat graphics, AND embedded high-res base64 raster layers for photos) **plus** a flattened PNG preview in one response. Ideal for ads, posters, and slides where copy or stats will be edited later in Figma/Illustrator without regenerating.

### API Rules & Limits

- **Parameter:** `generation_config.image_config.task: "svg_layering"` (Interactions API) or `imageConfig.task: "SVG_LAYERING"` (`generateContent`).
- **Single-turn only:** `previous_interaction_id` is unsupported.
- **No tools:** omit `google_search` / `image_search`.
- **Resolution:** defaults to `2K`; embedded rasters cap at `2K`.
- **Thinking:** `"medium"` default; raise to **`"high"`** for dense vector fidelity (otherwise complex art simplifies).
- **Timeout:** `>= 300s` (SVG runs take several minutes and bill at standard NB3 text + image output token rates).

### Formula A — New Layered Ad / Poster With Live Text

```text
[Layered design + format + aspect ratio] with editable vector text layers.
[Position] in [HEX color] [Standard/Web Font Name]: "[EXACT HEADLINE]";
smaller subline beneath: "[EXACT SUBLINE]";
[badge/button/stat]: "[EXACT COPY]".
[Subject / imagery description or keep clause for attached photo].
No other text.
```

**Worked example:**
```text
Turn this editorial portrait wearing over-ear headphones into a layered 16:9 campaign ad with editable vector text layers. Left side in warm white (#FAF5EE) Google Sans Display: "In your own world."; smaller subline beneath: "Noise-canceling headphones". Keep the subject, burgundy knit polo, armchair, lamp, vinyl shelves, and warm wood lighting untouched. No other text.
```

### Formula B — Rebuild an Existing Slide / Poster as Editable SVG

```text
Rebuild this slide as a layered SVG with live editable text layers for the headline, stat, and labels, keeping the [PHOTO ELEMENT] on its own layer.
```

### SVG Prompt Rules

- Always write `"layered"` and `"editable vector text layers"` in the prompt to reinforce `svg_layering`.
- Quote **every** text block with its role (headline, subline, stat, button) and end with `"No other text."`
- Name standard/web-available fonts (`Google Sans Display`, `Inter`, `Helvetica`, `Playfair Display`); proprietary fonts fall back to the closest visual match.
- Treat image-to-SVG as a **structured rebuild**, not a pixel trace: photographs stay as embedded raster layers while flat shapes and text become editable vector elements.

---

## 5. Three-Tier Precision Editing Ladder

Use the lightest control that solves the edit:

| Tier | When to Use | Inputs |
|------|-------------|--------|
| **1. Prompt + Keep Clause** | Color, material, lighting, localization, prop swaps | Source image + prompt ending with Keep Clause |
| **2. Soft-Mask (Doodles / Arrows)** | Move objects from A to B with natural shadow/lighting blending | Annotated image with circles/arrows (or 2-image clean+marked pair) |
| **3. Hard Binary PNG Mask** | Strict pixel lockdown outside target (faces, products, fixed layouts) | `base_image` + lossless binary PNG `mask` (+ optional unlabeled refs up to 14 total) |

### Tier 1 — Prompt + Keep Clause

```text
[Concrete change] on [unambiguous target] using [exact material / HEX color / reference].
Keep [every invariant: architecture, lighting, rug, camera angle, prior fixtures] identical. Change nothing else.
```
> Across multi-turn chains (5–8 edits), repeat the **exact same Keep Clause wording** on every turn to prevent architectural or camera drift.

### Tier 2 — Soft-Mask (Visual Markup)

```text
Move the [OBJECT] inside the dashed blue circle across to [TARGET LOCATION] where the blue arrow points, angled toward [REFERENCE]. Replace the [OBJECT] circled in red with [REPLACEMENT]. Remove all drawn marks and match the room's daylight and shadows. Keep [INVARIANTS] unchanged. Change nothing else.
```
If drawn ink persists in the output, switch to the 2-image pattern (`Image 1` clean + `Image 2` marked).

### Tier 3 — Hard Binary PNG Mask

**Hard API requirements (`v1beta`):**
- `base_image` (`reference_type: "base_image"` / `"BASE_IMAGE"`): **opaque only** (transparent base images are rejected), between `512x512` and the **`2K`** patch budget, ratio ≤ `8:1`. Need 4K/8K? Edit at `2K`, then upscale with `task: "upscale"`.
- `mask` (`reference_type: "mask"` / `"MASK"`): **strictly lossless `image/png`** (`image/jpeg` → `400`), matching the exact EXIF-oriented pixel width and height of `base_image` (apply `exif_transpose` first on camera JPEGs).
- **Polarity:** white (`> 127`) = editable (at least 1 white pixel required); black (`<= 127`) = locked.
- **Pairing:** at most one `base_image` and one `mask` per turn, always paired together. Unlabeled reference images (e.g., `image 2` product/garment) can be attached in the same turn.

**Masking rules:**
- **Mask the entire old object PLUS its cast shadow and reflection** with a small margin so no leftover hem or shadow stays behind.
- **No hand-painting needed:** run a quick `1K` `minimal`-thinking draft for a black-and-white silhouette (or extract the subject onto transparency) and use or invert it as your binary PNG mask.

```text
Replace only the masked [OLD OBJECT] with [NEW OBJECT from image 2 / description].
Keep [surrounding locked elements: pose, coat, lighting, background] locked.
```

---

## 6. Brand Control: 3D Packaging Wrap & Font Specimen Matching

### Wrapping a Flat Label Onto 3D Packaging

Start from an evenly lit blank product (`Image 1`) + flat label artwork (`Image 2`). Always describe surface physics (cylinder/creases/crushed metal, satin/matte ink finish, exposed metal rims, condensation droplets):

```text
Wrap the label from image 2 around the blank aluminum can in image 1 in satin #E2F13B ink with cobalt #1626C7 text, leaving the silver lid exposed and bending the wavy lettering under the water droplets.
```

### Reference Font Matching (Type Specimen)

Attach a typography specimen as `Image 2` instead of guessing font adjectives:

```text
Re-set only the headline words "NEXT" and "RISE" in image 1 to match the heavy slab-serif specimen in image 2, keeping height, color, milestones, and lighting identical.
```

### Localization on Curved Surfaces

Quote **every translated string verbatim** (including tiny labels on dials/caps), set `thinking_level: "high"` for curved packaging, and close with a Keep Clause.

---

## 7. Direct Upsampling to 2K / 4K / 8K (`task: "upscale"`)

Dedicated lossless-composition upscaler — skips generative edits so fine hairs, wing veins, pollen, and small typography stay faithful.

### Hard API Rules

- **Config:** `generation_config.image_config.task: "upscale"` (or `imageConfig.task: "UPSCALE"`), `response_format.image_size: "2K" | "4K" | "8K"` (default `"2K"`).
- **STRICTLY IMAGE-ONLY (NO TEXT PROMPT):** pass 1–14 images (or `previous_interaction_id`). Any text prompt returns **`400 INVALID_ARGUMENT`**.
- **STRICTLY NO `aspect_ratio`:** preserves each input's ratio; passing `aspect_ratio` returns **`400 INVALID_ARGUMENT`**.
- **8K staging rule:** `8K` requires at least a `2K`-tier input (> 2,048 patches of 32×32 px, ~4 MP, e.g. `2048x2048`). Sending a `1K` input directly to `8K` returns **`400`**. Stage it: **`1K` → `task: "upscale"` to `2K` → `task: "upscale"` to `8K`**.
- **8K logistics:** 70–120 MB PNGs, ~60s+ per image, max 1 image per 8K run. Set `timeout >= 300s` and use GCS delivery (`delivery: "uri"`, `gcs_uri`) in cloud pipelines.
- **Tools & thinking:** `google_search` is unsupported; `thinking_level` is ignored (0 thinking tokens billed).
- **Production habit:** draft and branch 1–2 hops from a sharp `1K`/`2K` master, then upscale approved winners last.

---

## 8. Troubleshooting & Quick Fixes

| Symptom | Cause & Fix |
|---------|-------------|
| `Layer 0` (background) turned transparent during decomposition | `background: "transparent"` was passed — omit `background` or set `"auto"` + `mime_type: "image/png"`. |
| Extracted layer shifted, enlarged, or centered | Low `thinking_level` or mismatched `aspect_ratio` → set `thinking_level: "high"`, exact source `aspect_ratio`, and `"keeping every element at its EXACT original pixel coordinates and scale (do not re-center, enlarge, or crop any layer)"`. |
| Light/dark fringe or painted checkerboard on transparent PNG | Prompt included `"checkerboard"`, `"white/black background"`, `"floor"`, or `"plinth"` → remove them; use only `"isolated on a transparent background. Zero white outline, zero outer glow."` |
| Leftover shadow or edge after binary mask edit | Mask hugged the silhouette too tightly → expand white mask area past the object's cast shadow and reflection. |
| Red circle/arrow ink persisted in final image | Markup was drawn on the only input → pass two inputs (`Image 1` clean original + `Image 2` marked copy) and instruct extraction/editing from `Image 1` with zero markup. |
| `400 INVALID_ARGUMENT` on direct upscaling | Check three things: remove any text prompt, remove `aspect_ratio`, and stage `1K → 2K → 8K` instead of `1K → 8K`. |
| `400 INVALID_ARGUMENT` on transparent generation | `mime_type: "image/jpeg"` conflicts with `background: "transparent"` → use `"image/png"` or omit `mime_type`. |
| SVG simplified vector detail or ignored custom font | Raise `thinking_level` to `"high"`, name web/standard fonts, and omit `previous_interaction_id` and `tools`. |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
