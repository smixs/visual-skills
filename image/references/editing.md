# Image Editing

Universal edit patterns across both model families. Execution logic differs by model:

- **Nano Banana (`NB3` / `2.1` / `2` / `Pro`):** Three-tier ladder on NB3 — (1) conversational prompt + mandatory **Keep Clause** (`"Keep X identical. Change nothing else."`), (2) soft-mask visual markup (circles/arrows; pass clean original + marked copy as two inputs to avoid ink bleed), (3) hard binary PNG mask (`base_image` + `mask`, up to 2K). Plus 3–6 layer PNG decomposition and alpha-preserving RGBA edits. See [layers-and-assets.md](layers-and-assets.md).
- **GPT Image (`2.6` / `2.5`):** Two-column **Change / Preserve / Constraints** contract (repeat Preserve every turn to prevent drift). On 2.6, start focused edits at **`complexity: low`** to lock surrounding details. Supports transparent PNG **`markup` overlays** (2.5 & 2.6 Image API) or alpha-channel **`mask`**. See [gpt-image.md](gpt-image.md).

Universal discipline: **one edit per iteration** — never try to change everything at once. When making multiple variants, branch **1–2 hops from your approved master** instead of chaining 7–8 sequential edits (long chains soften detail).

## Object Removal
```text
Remove [OBJECT] from this image.
Fill with [LOGICAL REPLACEMENT] matching surroundings.
Keep [PRESERVED ELEMENTS] exactly the same. Change nothing else.
```

Examples:
- `"Remove tourists, fill with cobblestones. Keep the facades, shadows, and lighting identical. Change nothing else."`
- `"Remove car, extend street naturally. Keep the buildings, trees, and afternoon light identical. Change nothing else."`

## Object Addition
```text
Add [OBJECT] to this image.
Position: [LOCATION]
Style: matching existing lighting and contact shadows
Scale: [RELATIVE SIZE]
Keep [PRESERVED ELEMENTS] unchanged. Change nothing else.
```

## Lighting Control
```text
Change lighting to [NEW LIGHTING].
Keep subject, geometry, and composition identical. Change nothing else.
```

Vocabulary:
- Golden hour / sunset / warm backlight
- Overcast / soft / diffused
- Night / dramatic / single practical source
- Rim lighting / silhouette

## Seasonal / Weather
```text
Turn scene into [SEASON/WEATHER].
Keep architecture and camera angle identical.
Adjust: [snow / leaves / reflections / wet pavement / sky].
Change nothing else.
```

## Colorization

**Photo:**
```text
Colorize this B&W photograph.
Era-appropriate colors for [DECADE].
Skin tones: natural, realistic, subtle film grain.
Preserve original composition, faces, and lighting contrast.
```

**Manga:**
```text
Colorize this manga panel.
Style: [vibrant anime / muted realistic]
Effects: [glowing / neon] for energy elements
Maintain: exact ink line art integrity and lettering.
```

## Restoration
```text
Restore this damaged photograph.
Fix: [tears / scratches / fading / stains]
Enhance: sharpness, tonal contrast
Preserve: original likeness, clothing details, and natural film grain.
```

## Localization
```text
Translate all [SOURCE] text to [TARGET]:
- "[ORIGINAL 1]" -> "[TRANSLATION 1]"
- "[ORIGINAL 2]" -> "[TRANSLATION 2]"
Maintain exact font style, sizing, color, and position.
Keep everything else identical. Change nothing else.
```

Cultural adaptation:
```text
Localize this [ORIGINAL] ad to [TARGET MARKET].
Background: [NEW LOCATION]
Translate: text to [LANGUAGE] (quote every string)
Keep: brand elements, product packaging, and core composition.
```

## Physics-Aware Material Edits
```text
Fill this glass with [LIQUID].
Add: realistic refraction, meniscus, and light condensation.
Match: existing lighting and reflections. Keep everything else unchanged.
```

```text
Add [MATERIAL] texture to [SURFACE].
Properties: [matte / glossy / satin], [rough / smooth].
Keep geometry, shadows, and surrounding scene identical.
```

## Conversational Refinement

After an initial edit, make single small nudges:
- `"Make the lighting slightly warmer. Change nothing else."`
- `"Increase contrast in the shadows only. Keep framing and colors unchanged."`
- `"Soften background bokeh slightly while keeping the subject razor-sharp."`

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
