# GPT Image — Specific Rules (2.6 & 2.5 Flare / Sunburst)

OpenAI's current GPT Image generation and editing models: **GPT Image 2.6** (released Nov 4, 2026) and **GPT Image 2.5** (Sep 2026). Both generations share the same 5-slot prompting syntax, 5-tier `quality` scale, size limits, and token pricing ($5/1M text in, $8/1M image in, $30/1M image out).

## Model Lineup & When to Use Which Version

| Model | Model ID | Endpoints | Role |
|-------|----------|-----------|------|
| **GPT Image 2.6 Flare** *(fast default)* | `gpt-image-2.6-flare` | Image API (`generations`, `edits`) | ~50% faster (down to ~6s at `quality: low`), adds `complexity`, native `svg`, looping `gif`, and `markup` overlay edits. Best for interactive iteration & high-volume ads |
| **GPT Image 2.6 Sunburst** *(detail flagship)* | `gpt-image-2.6-sunburst` | Image API (`generations`, `edits`) | Base model for demanding detail, dense typography, layout precision, and edit consistency; same 2.6 features and same token price as Flare |
| **GPT Image 2.5 Flare** | `gpt-image-2.5-flare` | Image API + **Responses API** + **Batch API** | Use when you need the Responses API tool or Batch API with fast turnaround; supports `markup` overlays |
| **GPT Image 2.5 Sunburst** | `gpt-image-2.5-sunburst` | Image API + **Responses API** + **Batch API** | Use when you need the Responses API tool or Batch API with maximum edit precision; supports `markup` overlays |
| **GPT Image 2** *(legacy)* | `gpt-image-2` | Image API / Responses | Migration-only. (`gpt-image-1`, `1.5`, `1-mini`, `chatgpt-image-latest`, and `dall-e-*` are retired/deprecated.) |

> **Selection rule:** Start with `2.6-flare` when speed matters, or `2.6-sunburst` when detail/layout/edit fidelity is critical (then test whether `2.6-flare` meets the bar at 2–3× faster turnaround). Stay on **`2.5-flare` / `2.5-sunburst`** whenever your integration runs through the **Responses API** or **Batch API** (2.6 is Image API only).

---

## Prompt Structure — 5 Slots

GPT Image responds strongest to explicit labeled sections for non-trivial requests (official OpenAI docs: *"organize the prompt as scene, subject, details, and constraints, using labeled sections"*):

```text
Scene: location, time of day, background, environment
Subject: primary focus — who or what is central
Important Details: materials, textures, lighting, camera angle, mood, composition
Use Case: editorial, product mockup, UI, poster, infographic
Constraints: what must NOT change/appear (no watermarks, preserve face, no extra text)
```

> The fifth slot (`Constraints`) is where mediocre prompts fail silently. Without explicit constraints, the model drifts.

### Minimal Example

```text
Scene: small Lisbon florist storefront at blue hour, wet cobblestones
Subject: woman in navy apron locking the front door, half-turned to camera
Important Details: warm interior glow spilling onto pavement, 50mm feel,
  soft contact shadows, brushed brass door handle, "Florista" hand-painted sign
Use Case: editorial photography
Constraints: no extra signage, no people in background, no text other than the sign
```

## Anti-Slop Rules

GPT Image is especially sensitive to filler language — vague praise actively degrades visual craft.

| Avoid | Write Instead |
|-------|---------------|
| `stunning`, `incredible`, `epic`, `gorgeous`, `masterpiece` | `overcast daylight`, `brushed aluminum`, `chipped paint`, `50mm feel` |
| `"minimalist brutalist luxury photoreal"` (tag soup) | `"cream background, heavy black sans-serif, asymmetrical type block, one hero object, generous negative space"` |
| `"like an Apple ad"` | concrete lighting, surface, and composition facts |
| Moody prose that buries functional requirements | direct statement: `"image must contain a transit kiosk"` |

---

## Quality vs. Complexity (Two Independent Levers on 2.6)

### 1. `quality` — Rendering Detail & Fidelity (2.5 & 2.6)

`quality`: `low` · `medium` · `high` · `xhigh` · `max` (+ `auto` default).

| Setting | When to Use |
|---------|-------------|
| `low` | High-volume, previews, latency-sensitive drafts (~6s on 2.6 Flare) |
| `medium` | Everyday default starting point |
| `high` | Small/dense text, infographics, portraits, identity-sensitive edits, brand assets |
| `xhigh` | Fine textures, intricate scenes, print-ready deliverables |
| `max` | Maximum fidelity — only when `xhigh` missed a concrete requirement |

### 2. `complexity` — Planning Depth Before Rendering (2.6 Only, No Separate Fee)

`complexity`: `low` · `medium` · `high` (defaults to **`high`** when omitted on both 2.6 Flare and Sunburst).

- **`low`:** **Recommended for targeted edits** (swap background, change sign, recolor object) — faster and avoids unwanted creative changes outside the target.
- **`medium`:** Balanced planning when layout is mostly specified.
- **`high`** *(default)*: Dense text, complex multi-object relationships, and open-ended compositions where the model plans staging. Warning: higher complexity adds latency and can introduce unwanted changes on tight edits.

**Official tuning rule:** Change one lever at a time. If layout/placement is wrong, adjust `complexity` while keeping `quality` fixed. If layout is right but small text or texture is soft, raise `quality` at the same `complexity`.

---

## New Native Output Formats on GPT Image 2.6

`output_format`: `"png"` (default) | `"webp"` | `"jpeg"` | **`"svg"`** (2.6 generations) | **`"gif"`** (2.6 generations & edits). `output_compression` (0–100) applies only to `jpeg` and `webp`.

### 1. Native Vector SVG (`output_format: "svg"`, 2.6 Generations Only)

Produces a true scalable `.svg` vector file (clean paths for logos, badges, icons, flat marks).
- **Rules:** Generations only (not supported on `/images/edits`). Requires `n=1`. Supports `background: "transparent"`. **Omit** `stream`, `partial_images`, `prompt_rewriter`, and `output_compression`.
- **Optional SVG author tuning:** `svg: { model, reasoning: { effort: "none" | "minimal" | "low" | "medium" | "high" | "xhigh" | "max" } }` — independent of image `complexity` (which controls the reference image).
- **Billing:** bills both the image model's reference-image tokens and the SVG author's tokens (`svg_usage`).

```text
Subject: "Field & Flour" artisan bakery emblem — a golden rustic sourdough loaf flanked
  by two minimalist wheat sprigs above a two-line cream serif wordmark "FIELD & FLOUR"
Important Details: flat vector geometry, crisp scalable paths, limited 3-color palette
  (#1E2B24 deep pine, #D9A441 warm wheat, #F7F1E3 cream), balanced negative space
Use Case: reusable scalable brand logo
Constraints: single centered emblem, clean vector shapes, no photorealistic shading,
  no gradients unless essential, no extra text, no background clutter
```
*(Settings: `model: gpt-image-2.6-sunburst`, `output_format: svg`, `background: transparent`, `n: 1`.)*

### 2. Native Animated Looping GIF (`output_format: "gif"`, 2.6 Generations & Edits)

Creates short looping animations (brand mascots, social reactions, product motion, animated storyboards — even from a rough sketch).
- **Parameters:** `frame_count`: integer `2`–`16` (default `9`); `frame_duration_ms`: `20`–`655350` (default `200`, rounded to nearest 10 ms — e.g., 9 frames × 200 ms = 1.8s loop). Typical size: `512x512`.
- **Restrictions:** No `stream`, `partial_images`, `mask`, or `output_compression`.
- **Prompting rule for smooth loops:** Always specify a **clear starting pose**, the **micro-action arc**, a **return to the starting pose**, and explicitly lock the camera (`"Keep the camera still. Make the motion loop smoothly."`).

```text
A little monkey in an olive-green hooded coat stands in a snowy pine forest at dusk.
A wooden cabin glows in the background. The monkey holds a glowing amber paper lantern
at chest height, slowly lifts it, looks up and blinks, then lowers it back to its
starting pose. Keep the lantern in its hands and the camera still. Make the motion loop smoothly.
```
*(Settings: `model: gpt-image-2.6-sunburst`, `output_format: gif`, `size: 512x512`, `quality: high`, `frame_count: 9`, `frame_duration_ms: 200`.)*

*(Alternative for sprite-sheet control: request `"Exactly 6 sequential frames arranged in a precise 3-column by 2-row grid, read left-to-right then top-to-bottom, identical panel dimensions, fixed camera, sixth frame transitions smoothly toward the first. No borders, no gutters, no panel labels."`)*

---

## Sizes & Transparency

- **Max edge:** ≤ `3840` px; **both edges:** multiples of `16`.
- **Aspect ratio:** between `1:3` and `3:1` *(for `4:1` / `8:1` extremes, use Nano Banana)*.
- **Total pixels:** `655,360` to `8,294,400` (above `2560x1440` is experimental; max `3840x2160`).
- **Common presets:** `1024x1024`, `1536x1024`, `1024x1536`, `1536x864` (16:9 slide), `1088x1360` (4:5 ad, divisible by 16), `2048x2048`, `3840x2160`.
- **`background`:** `auto` | `opaque` | `transparent` (use `png`, `webp`, or `svg`; always inspect the decoded alpha channel).

---

## Text in Image

- Put literal copy in `"..."` or ALL CAPS.
- Specify occurrence count (`"render the tagline exactly once"`).
- Name font weight, size, color, and position explicitly; spell unusual brand names cleanly.
- Anti-hallucination guard: `"no extra text, no duplicate text, no watermarks"`.
- For small copy: `"100 percent readable and physically believable"` + `quality: high` (or `xhigh` for print-ready dense type).

---

## Editing — Two-Column Logic, Markup Overlays & Masks

Endpoint: `POST /v1/images/edits` (2.6 & 2.5) or Responses API `image_generation` tool (2.5 only). On 2.6, start targeted edits with **`complexity: low`** so untouched areas stay locked. Omit deprecated `input_fidelity` (high fidelity is always on).

```text
Change: [single concrete change]
Preserve: face, identity, pose, lighting, framing, background, geometry, text, layout
Constraints: no extra objects, no redesign, no drift
```

### Markup-Guided Edits (2.6 & 2.5 Image API)

Instead of painting a strict binary alpha mask, pass the original image (`image`) plus a **transparent PNG annotation overlay** (`markup`) of the exact same pixel dimensions with a hand-drawn circle/arrow marking the target:
- `markup` applies only to the **first** input image; additional images act as references.
- **Omit `mask`** when sending `markup`.
- Always end with a removal line for the drawn mark:

```text
Recolor the striped vase inside the red circle to solid cobalt blue ceramic.
Keep its shape, the dried stems, and the rest of the kitchen unchanged.
Remove the red circle from the finished photo.
```

### Alpha Mask Edits (Image API & Responses API)

When using `mask` instead of `markup`: mask must match image format and dimensions (< 50 MB) and **must contain an alpha channel** (transparent pixels = edit region).

### Core Edit Patterns

- **Virtual try-on:** `"Change garments only. Preserve exact face, body shape, pose, hair, expression, background, camera angle. Match lighting/shadows so outfit looks naturally worn."`
- **Object removal:** `"Remove [X]. Do not change anything else."`
- **Lighting/weather swap:** `"Change ONLY environmental conditions: lighting direction/quality, shadows, atmosphere, precipitation. Preserve identity, geometry, camera angle, object placement."`
- **Translate in place:** `"Translate the text in the infographic to [language]. Do not change any other aspect of the image."`
- **Transparent cutout:** `"Extract the product from the input image and isolate it on a fully transparent background. Centered product, crisp silhouette, no halos/fringing. Preserve product geometry and label legibility exactly. Do not add a solid backdrop, checkerboard, scenery, or shadow."`

---

## Multi-Image — Up to 16 References

Index every reference with an explicit role (and state what NOT to copy when using layout/ad references):

```text
Image 1: base scene
Image 2: jacket reference (apply only the jacket fabric/cut to subject in Image 1)
Image 3: lighting reference (apply golden-hour quality from Image 3)
```

## Use-Case Templates

### Photoreal Editorial
```text
Scene: [location, time, weather]
Subject: [who, action, framing]
Important Details: [lens feel, light source, surface wear, imperfections, real texture]
Use Case: editorial photograph, looks like a real photo
Constraints: no glamorization, no heavy retouching, no studio gloss
```

### UI Mockup
```text
Scene: [device frame, e.g. iPhone 16 Pro]
Subject: [screen/app name] — describe AS IF IT EXISTS, not concept art
Important Details: layout, hierarchy, real interface elements, exact copy in quotes,
  typography behavior, spacing, state
Use Case: shipped product screenshot
Constraints: no sketch language, no placeholder text, no Lorem Ipsum
```
*(Settings: `quality: high`, `complexity: high` on 2.6.)*

### Marketing Creative with Text
```text
Scene: [environment]
Subject: [hero element]
Important Details: [composition, palette, mood]
Use Case: ad creative for [audience]
Text: "EXACT HEADLINE" in [font style], [color], [position], exactly once
      "exact subhead" in [font style], [color], [position]
Constraints: no extra text, no duplicate text, no watermarks, no unrelated logos
```
*(Settings: `quality: high`, custom 4:5 Meta size `1088x1360`.)*

## Check the Result (Official Checklist)

- Is every text string accurate, spelled cleanly, and legible at all sizes?
- Did identity, product shape, labels, and reference details hold without drift?
- Did the edit modify ONLY the requested region (and remove any red markup circle)?
- For transparent PNG/WebP/SVG, does the decoded file have a real alpha channel (no painted backdrop)?

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
