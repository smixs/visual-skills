# Nano Banana — Specific Rules (Full Family: NB3, NB2.1, NB2, NB2 Lite, NBP)

Google's native multimodal thinking image-generation family. All five tiers remain usable depending on budget, latency, resolution, and feature needs; **Nano Banana 3** (`gemini-nano-banana-3`, released Dec 8, 2026, adapted from Gemini 3.6 Flash) is the primary default for new work.

## Model Lineup

| Tier | Model ID | Resolutions | Thinking Levels | Best Role |
|------|----------|-------------|-----------------|-----------|
| **NB3** *(default)* | `gemini-nano-banana-3` | 1K, 2K, 4K, **8K**, custom WxH | `minimal`, **`medium`** (def), `high` | Flagship: 3–6 PNG layers, native RGBA alpha, editable layered SVG, hard binary masks, direct 8K upscale, dense visual perception, Web+Image grounding, Video/PDF input |
| **NB2.1** | `gemini-nano-banana-2.1` | 1K, 2K, 4K | `minimal`, **`medium`** (def), `high` | Everyday generation & strong stylization (1098 Elo vs. NB3 1040) at lower cost; no layers/alpha/SVG/8K |
| **NB2** | `gemini-3.1-flash-image` | **0.5K (512px)**, 1K, 2K, 4K | **`minimal`** (def), `high` | Previous-gen workhorse; **only tier supporting `0.5K`** for ultra-cheap exploratory drafts |
| **NB2 Lite** | `gemini-3.1-flash-lite-image` | 1K only | **`minimal`** (def), `high` | Fastest 1K drafts (~4s) & high-volume runs; no Search grounding or multi-ref consistency |
| **NBP** (Pro) | `gemini-3-pro-image` | 1K, 2K, 4K | Always `high` (cannot disable) | **Interleaved text + images** (illustrated stories/guides), up to 5 character refs + 3 explicit style refs |

> For NB3-exclusive production workflows, load the dedicated reference files:
> - **Alpha PNGs, 3–6 PNG layers, cutouts, editable SVG, hard masks, 3D packaging wrap, direct 8K upscale** → [layers-and-assets.md](layers-and-assets.md)
> - **Zero-shot computer vision (segmentation masks, metric depth, 3D surface normals, G-buffer relighting, shader sheets)** → [visual-perception.md](visual-perception.md)

---

## Prompt Style

### 1. Narrative Scene Formula (All Tiers)

Write connected natural language (1–2 paragraphs). The model follows physical cause and effect far better than a comma-separated pile of tags:
**Subject + Action + Location/context + Composition + Style/specs**

```text
A matte ceramic espresso cup with a thin gold rim, steam rising from fresh crema,
resting solidly on a travertine counter in morning window light. Low angle, cup in
the left third with clean space on the right for copy.
```

### 2. Photographer's Brief (Version-Specific Optics Rule!)

- **On Nano Banana 3:** Optical specs **work**. Google Cloud's official NB3 prompting guide recommends naming camera format, focal length, and film stock — and lets you lock one approved `50mm` portrait and swap only the focal length (`24mm` low-angle wide, `85mm` shallow-depth close-up) across turns while holding likeness and wardrobe steady.
- **On NB2 / NB2 Lite / NBP:** Numerical lens specs (`50mm`, `f/2.8`, `ISO 400`) are largely ignored — describe the visual effect instead (`shallow depth of field`, `wide-angle distortion`, `natural film grain`).

**NB3 Photographer's Brief formula:** `Camera / lens / film + Light + Imperfect real-world texture + Short avoid list`

```text
Shot on a medium-format 6x7 film camera, 105mm lens, warm 400-speed color negative
film, natural window light. Visible skin pores, natural fabric weave, and creases.
Avoid: airbrushed skin, HDR, CGI sheen, stock-photo posing.
```

### 3. Positive Framing + Two Valid Exceptions

Describe what IS present (`"empty cobblestone street"`, not `"no cars"`). Keep negatives strictly for:
- Clean exclusions: `"no logos, no watermarks, no extra text"`.
- Direct removals: `"remove the mug"`.

---

## Four Universal Habits for Nano Banana 3 (Official Google Cloud Guide)

1. **End every edit with a Keep Clause.** The model sees every object in the frame but does not know which ones you care about. Draw the red line explicitly:
   `"Keep the exact camera angle, window frames, walls, lighting, and all previously placed fixtures identical. Change nothing else."`
   In multi-turn sessions (5–8 turns), repeat the **exact same wording** every turn to lock geometry.
2. **Target one unambiguous element.** Point by position (`"the pendant lamp on the left"`), reference number (`"image 2"`), colored visual markup (`"circled in red"` — pass clean original + marked copy as two inputs to prevent ink bleed; see [layers-and-assets.md](layers-and-assets.md)), or a binary PNG mask.
3. **Dual-reinforce dedicated modes.** Turn on `background: "transparent"` or `task: "svg_layering"` in config AND state it in the prompt (`"isolated on a transparent background"`, `"layered ... with editable vector text layers"`). **Only exception: `task: "upscale"`**, where text prompts are forbidden and return HTTP `400`.
4. **Branch 1–2 hops from an approved master, upscale last.** Chaining 7–8 sequential edits softens detail layer by layer. Draft and lock a sharp `1K`/`2K` master, branch variants 1–2 hops from it, and run `task: "upscale"` to `4K`/`8K` as the final step.

---

## Core Family Capabilities

### Thinking Levels (`minimal` | `medium` | `high`)

Thinking is always on (the model draws up to 2 hidden interim "thought images" — not billed as images, though thinking tokens bill at text-output rates).

| Level | Supported On | Best For |
|-------|-------------|----------|
| **`minimal`** | NB3, NB2.1, NB2 (def), NB2 Lite (def) | Fast drafts, straightforward edits, 1K silhouette masks |
| **`medium`** | NB3 (def), NB2.1 (def) | Everyday generation, single edits, simple 3-layer studio splits |
| **`high`** | NB3, NB2.1, NB2, NB2 Lite, NBP (locked) | Dense typography, complex layouts, **Layer Decomposition** (required to hold coordinates), curved-packaging translation, dense SVG vectors, **Visual Perception** |

*(Never pass `max_output_tokens` — unsupported on Nano Banana models and can cause incomplete/failed requests. Control budget via `thinking_level` and `image_size`.)*

### Grounding: Google Web Search + Image Search (NB3, NB2.1, NB2)

Configure `google_search` with `search_types` (individually or together; unsupported on NB2 Lite):
- **`web_search`** — current facts, weather, charts, verified numbers for infographics.
- **`image_search`** — visual accuracy for real buildings, bridges, landmarks, animal/plant species. *(Does not work for real people.)*

Formula: **Source / what to look up + What to pull + Visual format**:
```text
Search for typical fermentation, roasting, conching, and tempering times and temperatures
for single-origin dark chocolate, then design a 16:9 five-stage process slide titled
"BEAN TO BAR" with rounded photo cards and verified timings and temperatures beneath each stage.
```
*(Always verify generated numbers, dates, and citations before publishing.)*

### Video-to-Image & PDF-to-Image (NB3, NB2.1, NB2, NB2 Lite)

Pass an `MP4`, public **YouTube URL**, or **PDF** alongside the prompt to produce thumbnails, storyboards, infographics, or executive slides:
```text
Summarize the three Q3 growth drivers from this PDF into a clean 16:9 executive slide in #1A73E8 and #1F1F1F.
```

### Multi-Reference Limits (Up to 14 Images)

| Reference Role | NB3 / NB2.1 / NB2 | NBP (Pro) |
|----------------|-------------------|-----------|
| High-fidelity objects | up to 10 | up to 6 |
| Character consistency | up to 4 | up to 5 |
| Dedicated style refs | via prompt role | up to 3 |

Number every image explicitly **and state what NOT to copy** so unwanted lighting or backdrops do not bleed in:
```text
Image 1: empty room (keep architecture and daylight)
Image 2: terracotta sofa (place along back wall; ignore studio backdrop)
Image 3: brass pendant lamp (hang centered above coffee table)
```

### Aspect Ratios, Resolutions (0.5K–8K) & Custom `WIDTHxHEIGHT`

14 presets: `1:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, `21:9`, plus extreme ratios **`1:4`, `4:1`, `1:8`, `8:1`** (supported on NB3, NB2.1, NB2; unlisted ratios between `1:8` and `8:1` can be described in text).

NB3 defines resolution tiers by **pixel area** (so `16:9` at `8K` outputs `10880x6120`, ~66.6 MP):

| Ratio | 1K (1,120 tok) | 2K (1,680 tok) | 4K (3,780 tok) | 8K (11,340 tok, NB3 only) |
|-------|----------------|----------------|----------------|---------------------------|
| `1:1` | 1024×1024 | 2048×2048 | 4096×4096 | 8192×8192 |
| `3:4` / `4:3` | 864×1152 | 1752×2336 | 3504×4672 | 7008×9344 |
| `9:16` / `16:9` | 756×1344 | 1530×2720 | 3060×5440 | 6120×10880 |
| `1:4` / `4:1` | 512×2048 | 1024×4096 | 2048×8192 | 4096×16384 |
| `1:8` / `8:1` | 352×2816 | 704×5632 | 1408×11264 | 2816×22528 |

- **Custom `WIDTHxHEIGHT`** (NB3 API/SDK): edges `512`–`5632` px in steps of `32`, total area ≤ `2048x2048`, ratio ≤ `8:1`. **Mutually exclusive with `aspect_ratio`** (omit `aspect_ratio` when using custom dimensions).
- Always use an **uppercase `K`** (`"1K"`, `"2K"`, `"4K"`, `"8K"` — lowercase `"1k"` is rejected).
- **`0.5K` (`512px`)** is only on **NB2** (`gemini-3.1-flash-image`), not NB3 or NB2.1.
- Use **`2K`** for dense text and fine detail (`1K` blurs small copy).

### JSON for Complex Scenes (5+ Elements)

```json
{
  "subject": {"description": "main subject", "expression": "emotion/pose"},
  "photography": {"camera": "medium-format 6x7", "lens": "85mm", "angle": "eye-level", "shot_type": "waist-up"},
  "background": {"setting": "location", "lighting": "soft natural"}
}
```

---

## Editing, Multi-Turn & Text Rendering

- **Interactions API (`previous_interaction_id`)** maintains server-side state without re-uploading prior image bytes (do not mix different models inside one session).
- **One change per turn + Keep Clause** at the end. For visual markup, binary PNG masks, RGBA alpha edits, 3–6 layer splits, editable SVG, or 8K upsampling → [layers-and-assets.md](layers-and-assets.md).
- **Text rendering (100+ languages):** works well with multi-language frames. For hard copy: (1) generate text first, then place into the image; (2) use `2K` + `thinking_level: "high"`; (3) pass a font type-specimen image as `Image 2` to match exact typography; (4) use `task: "svg_layering"` (NB3) when copy must stay live-editable.

## Keyframes & Layers for Video

Nano Banana is the still-image layer upstream of the `video` skill (Veo 3.1, Kling 3.0, Seedance 2.5, Gemini Omni). Lock identity, framing, target aspect ratio, and visible copy BEFORE animation.
- **NB3 bonus:** output 3–6 aligned parallax PNG layers ([layers-and-assets.md](layers-and-assets.md)) or depth + normal maps for 2.5D relighting ([visual-perception.md](visual-perception.md)).
- Hand off to video with a motion brief — never re-describe what is already rendered in the still.

## API Gotchas & Known Limitations

- **Required NB3 setup:** `api_version: "v1beta"`, global endpoint (`location="global"` — regional endpoints return `404`), `google-genai >= 3.8.0`, client `timeout >= 300s` for layers, SVG, `4K`, and `8K`.
- **Unsupported / ignored params (return HTTP 400 or no-op on NB3):** `temperature`, `topP`, `topK`, `seed` (ignored), `max_output_tokens`, `urlContext`, custom `functionDeclarations`.
- **Default MIME gotcha:** when `mime_type` is omitted and the scene is opaque, NB3 defaults to `image/jpeg`. Always pass `mime_type: "image/png"` for layers, masks, alpha, and visual perception.
- **Known failure modes (official Model Card):**
  - Small text / long paragraphs blur at `1K` → use `2K` + `thinking_level: "high"` or `svg_layering`.
  - Rare persistent subject pose during edits → explicitly request a new pose/head angle.
  - Occasional left/right spatial confusion → anchor to landmarks in frame or use visual markup.
  - Overcooked HDR / plastic skin → specify pores, natural texture, film grain, light bounce, and `"Avoid: airbrushed skin, HDR, CGI sheen"`.
  - All outputs include invisible **SynthID** watermarks and **C2PA** Content Credentials.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
