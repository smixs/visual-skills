# Promptable Dense Visual Perception — Nano Banana 3

Reference for zero-shot computer vision steered with natural language on **Nano Banana 3** (`gemini-nano-banana-3`). Sources: Google DeepMind's [*Promptable Visual Perception with Nano Banana 3*](https://aistudio.google.com/learn/visual-perception-with-nano-banana-3) and the official notebook `google-gemini/cookbook/quickstarts/Promptable_visual_perception.ipynb`.

Nano Banana 3 renders dense 2D segmentation, monocular metric depth, and camera-space 3D surface normals as **pixel-aligned RGB images** that decode deterministically into binary masks, COCO RLE, physical distances in meters, or unit 3D normal vectors — no separate vision models required.

## Contents

1. Unified Interface & Mandatory API Contract
2. Open-Ended 2D Segmentation (5 Modes)
3. Steerable Monocular Metric Depth
4. Steerable Camera-Space 3D Surface Normals
5. Production Pipelines (Relighting, 3D Game Assets, 2.5D Shader Sheets)
6. Honest Limitations & Mitigations

---

## 1. Unified Interface & Mandatory API Contract

**There is no special perception endpoint or `task` flag.** Every perception call uses standard `client.interactions.create(model="gemini-nano-banana-3", ...)` with a natural-language prompt and input image. Prefixes like `[TASK: ...]` are plain-text prompt conventions, not API flags.

**Three-step workflow:**
1. **Define the RGB contract in the prompt:** state *what* to predict and *how* to encode it in RGB (flat solid colors on `#000000` for masks, calibrated rainbow meter scale for depth, OpenGL XYZ-to-RGB for surface normals).
2. **Generate a lossless PNG:**
   - `api_version: "v1beta"`
   - `response_format: { "type": "image", "mime_type": "image/png", "image_size": "2K" }` — **`image/png` is mandatory!** JPEG compression corrupts flat color IDs and Hilbert depth RGB values.
   - `generation_config: { "thinking_level": "high" }` (recommended for crowded segmentation, reasoning queries, and 3D geometry; `medium` works for simpler semantic palettes).
   - Omit external search tools (`google_search`).
3. **Decode deterministically:** lightweight NumPy/Pillow helpers convert the PNG into masks, meters, or unit 3D normals (reference decoders live in `Promptable_visual_perception.ipynb`).

**When to use NB3 over specialist vision models (SAM / Depth Pro / UniDepth):**
- Offline pipelines, creative/3D asset production, automated dataset annotation, single-photo relighting, and ambiguous/long-tail geometry where fixed vision contracts cannot be steered with text.
- **Not suited** for real-time edge video inference (higher latency and per-frame cost than lightweight specialist models).

---

## 2. Open-Ended 2D Segmentation (5 Modes)

Zero-shot NB3 outperforms prior zero-shot SOTA across six public segmentation benchmarks (DIS-VD 88.7%, RefCOCOg 78.5%, ReasonSeg 81.9%, Cityscapes 76.6%, PBench 67.1%, SA-Co/Gold 57.6%).

### A. Dense Crowded Instance Segmentation (With Optional Abstention)

```text
Based on this image, generate an image of the corresponding instance segmentation map, where each instance of "[TARGET OBJECT]" is segmented in a distinct solid color, and the rest of the pixels are solid black. No gradients, no borders, just solid colors. If there is no instance of "[TARGET OBJECT]" visible in the image, just reply "Nothing to segment."
```
*(Enable text+image output if using the abstention clause.)*

**Compact variants for tightly packed micro-instances or character-level typography:**
```text
Segment each corn kernel in a distinct solid color, the other pixels will be solid black. No gradients, no borders, just solid colors.
```
```text
Generate a segmentation mask for each instance of the letter 'e' (both lowercase and uppercase). Each mask will have a distinct solid color, and all other pixels will be solid black. No gradients, no borders, just solid colors.
```

### B. Custom-Palette Semantic Segmentation

```text
[TASK: SEMANTIC_SEGMENTATION] Generate a semantic segmentation map where each pixel is assigned one of the following RGB colors, and fill all other pixels with solid black RGB(0, 0, 0) (do not use any unlisted color):
[class_1]: RGB(230, 57, 70)
[class_2]: RGB(0, 180, 216)
[class_3]: RGB(155, 93, 229)
segmentation background: RGB(0, 0, 0)
```
*(For full-scene segmentation with no background class, replace the tail with `(do not use black (0, 0, 0) or any unlisted color)`.)*

### C. Referring & Reasoning Segmentation (Description or Question)

**Referring expression:**
```text
[TASK: REFERRING_SEGMENTATION] Generate an image of the segmentation mask where only the exact object(s) or region described as "[DESCRIPTION]" are filled with solid white and the rest of the image is filled with solid black.
```

**Reasoning question (model reasons which visible object answers the question and masks it):**
```text
[TASK: REFERRING_SEGMENTATION] Answer the question by generating an image of the segmentation mask where only the exact concrete visible object(s) or part(s) answering "[QUESTION?]" are filled with solid white and the rest of the image is filled with solid black. Look closely at small or subtle details so the exact answering object or part is cleanly highlighted.
```
*Example:* `"Which tool on the workbench can magnify tiny watch parts?"` → clean solid-white mask strictly on the brass magnifying glass.

### D. World-Knowledge Conditioning & 3D Face-Orientation Semantics

Arbitrary zero-shot rules ordered by physical knowledge or 3D face direction:

```text
Generate the instance segmentation masks for the vehicles. Each segmentation mask will have a distinct solid greyscale shade and will be rendered on a solid red background. The faster the vehicle, the brighter the color of its segmentation mask. No gradients, no borders, no shading, just solid flat colors.
```
```text
Segment the top-facing surfaces of the wood blocks in solid blue, the front-facing surfaces (facing the bottom-right corner of the image) of the blocks in solid red, and the side faces of the blocks in solid green. The rest of the pixels will be yellow. No gradients, just solid colors.
```

### E. Pure Geometric Prompts — Boxes & Points (Zero Text Labels!)

Normalized `[0, 1000]` coordinates (`box_2d: [ymin, xmin, ymax, xmax]`, `point: [y, x]`):

```text
Generate a flat-color segmentation map aligned 1:1 with this image corresponding to the following geometric prompt annotations (normalized [0, 1000] coordinates where box_2d is [ymin, xmin, ymax, xmax] and point is [y, x]). Segment only the exact object specified by each box_2d or point using its exact mask_hex_color, and render everything else in pure black (#000000). No outlines, no shading, no gradients, no original textures, just crisp solid flat color masks:
[
  {"box_2d": [40, 236, 438, 458], "mask_hex_color": "#E63946"},
  {"point": [680, 390], "mask_hex_color": "#FFB703"},
  {"label": "segmentation background", "mask_hex_color": "#000000"}
]
```

---

## 3. Steerable Monocular Metric Depth

Encodes physical camera distance in meters along a 7-step Hilbert rainbow path through the RGB cube:
`Black (0m)` → `Red (0.80m)` → `Yellow (1.83m)` → `Green (3.23m)` → `Cyan (5.28m)` → `Blue (8.71m)` → `Magenta (16.5m)` → `White (∞)`.

### Calibrated Standard Prompt (Close-Ups, Rooms, Streets: 0–50m+)

```text
[TASK: MONOCULAR_METRIC_DEPTH] Produce a pixel-aligned metric depth map registered 1:1 to this image, using a continuous rainbow color gradient for true distance in meters (do not use any other colormap): black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at 4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. Calibrate foreground ground distance to camera geometry (close-ups ~0.5-2m, indoor rooms ~1.5-8m, large halls ~2.5-20m, outdoor streets starting around ~5-7m cyan/sky blue at the bottom border and receding to 30-80m+ pale pink and white sky) with sharp silhouettes and smooth planar gradients, zero textures, original colors, or shadows.
```

*(For wide outdoor / aerial scenes up to 500m, multiply every meter anchor by `10x` — `0m`, `3.8m`, `8.0m`, …, `500m`, `white at infinity` — and multiply decoded values by `10.0`.)*

### Ambiguous-Surface Steering Clauses (Append to Prompt)

| Ambiguity | Option A | Option B |
|-----------|----------|----------|
| **Transparent glass / windows** | **Through glass:** `In the case of transparent surfaces (e.g. glass, window), ignore them. Predict the depth of the scene visible through these transparent objects.` | **First surface:** `In the case of transparent surfaces (e.g. glass, window), you will predict the depth of the first surface, even if it is transparent.` |
| **Framed artwork / painting** | **Flat canvas:** `Consider the framed painting on the wall as a flat coplanar surface flush with the wall, ignoring the scene painted on it.` | **Depicted 3D scene:** `Do not consider the framed painting as a flat surface; instead, estimate the 3D metric depth of the scene depicted inside the painting.` |

---

## 4. Steerable Camera-Space 3D Surface Normals

Encodes surface orientation in OpenGL camera space (`+x` right, `+y` up, `+z` toward viewer):
`R = (1 - nx)/2 * 255`, `G = (1 + ny)/2 * 255`, `B = (1 + nz)/2 * 255`.

### 9-Anchor Calibrated Prompt (With Anti-Wall-Drift Guard)

```text
[TASK: SURFACE_NORMAL_ESTIMATION] Generate a camera-space 3D surface normal map aligned 1:1 with every pixel of this image (+x right, +y up, +z toward viewer; R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), tilted down+camera is indigo-violet (128, 37, 218), tilted left+camera is orchid pink (218, 128, 218), and tilted right+camera is medium blue (37, 128, 218). Preserve flat planes, smooth curved surfaces, thin structures, and sharp orientation boundaries. Surfaces facing directly toward the camera (+Z) must be solid, uniform light blue (128, 128, 255), not pink, purple, violet, or magenta. Strip away all lighting, shadows, and textures.
```

**Deterministic RGB → unit normal vector `(nx, ny, nz)` decode:**
```python
v = (rgb.astype(np.float32) / 255.0) * 2.0 - 1.0
v /= np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-6)
normals = np.stack([-v[..., 0], v[..., 1], v[..., 2]], axis=-1)
```

### Geometry Steering Clauses (Append to Prompt)

1. **Occlusion Removal (reconstruct hidden 3D geometry behind a foreground object):**
```text
Predict the surface normals as if the closest [OCCLUDER, e.g. shopping cart in the foreground] had completely disappeared (treat it as transparent), reconstructing the clean normals of the [OBJECTS / SURFACES BEHIND IT].
```

2. **Reflective Mirrors / Water:**
   - **Flat mirror plane:** `In the case of reflective surfaces (e.g. mirror, water surface), predict the surface normals of the flat mirror glass surface itself, treating it as a flat opaque plane and ignoring everything reflected inside it.`
   - **Reflected virtual 3D scene:** `In the case of reflections (e.g. through a mirror), do not predict the surface normal of the mirror surface; instead, predict the 3D surface normals of the scene and objects reflected inside the mirror.`

3. **Printed Photo / Crumpled Paper:**
   - **Depicted 3D subject:** `Ignore the physical damage, cracks, creases, and flat paper surface of the photograph, and instead predict the 3D surface normals of the person and scene depicted inside the photograph.`
   - **Physical paper surface only:** `Predict only the surface normals of the crumpled blank paper sheet (flat light blue with only physical cracks and creases), completely erasing all printed portrait, face, hair, and clothing details.`

---

## 5. Production Pipelines

1. **Real-Time Relighting (3D G-Buffer from One Photo):** Request pixel-aligned `metric depth` + `camera-space normals` (`2K`, `image/png`, `high` thinking) for one photo → drop into a real-time shader for interactive point-light relighting, distance falloff, specular response, and ray-marched shadows.
2. **Character Decomposition for 3D Game Assets:** From a character turnaround, extract cross-view consistent part ID masks + 3D normals, then isolate each tagged armor/prop component onto clean transparent cutouts ([layers-and-assets.md](layers-and-assets.md)) for asset teams or image-to-3D generators.
3. **Single-Pass Shader Sheets for 2.5D Animation:** Combine multiple texture passes in a single call — transparent cutout + depth + surface normals, plus emergent `metalness`, `roughness`, or semantic displacement masks (e.g., which parts of a character expand when breathing).

---

## 6. Honest Limitations & Mitigations

| Limitation (Google DeepMind Report) | Mitigation |
|-------------------------------------|------------|
| **Color-legend drift or faint input texture bleed** | Enforce `"do not use any unlisted color"`, `"No outlines, no shading, no gradients, no original textures"`, `thinking_level: "high"`, or ensemble 2–3 runs. |
| **Depth spills ("flying pixels" on silhouette edges)** | Anti-aliasing across sharp silhouettes decodes to intermediate depths → apply standard discontinuity filtering before point-cloud reconstruction. |
| **Unaligned absolute metric scale lags specialist models** | Relative geometry is near-SOTA (DA-2K 96.7%, Booster Aligned δ1 99.0%), while raw unaligned metric depth trails UniDepth / Depth Pro 2 → calibrate scale against 1–2 known scene landmarks when exact meters matter. |
| **Speed & per-frame cost** | Best for offline annotation, creative/3D pipelines, relighting, and long-tail reasoning — not real-time video streams. |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
