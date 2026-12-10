# Text Rendering & Infographics

Universal styles, layout types, and examples across both model families. Rendering mechanics differ by model:

- **Nano Banana (`NB3` / `2.1` / `2` / `Pro`):** SOTA across 100+ languages, multi-language in one frame. Name fonts directly or pass a font **type-specimen image** as `Image 2`. For dense copy or curved-packaging localization, use `2K` + `thinking_level: "high"`. For **live editable text**, use NB3 `task: "svg_layering"` (returns editable `<text>` + `<g>` groups + embedded photo layers). See [nano-banana.md](nano-banana.md) and [layers-and-assets.md](layers-and-assets.md).
- **GPT Image (`2.6` / `2.5`):** Quote `"EXACT TEXT"` or ALL CAPS, add `"render exactly once, no extra text, no duplicate text"`, use `quality: high` (or `xhigh` for print-ready small type) and `complexity: high` on 2.6 for dense multi-label layouts. For clean vector logos/marks, use 2.6 `output_format: "svg"`. Strongest on strict Color/Font Control. See [gpt-image.md](gpt-image.md).

## Prompt Structure

```text
Create an educational infographic about [TOPIC].
Target Audience: [GRADE/LEVEL]
Content: [SPECIFIC FACTS/SEQUENCE]
Title: "[TITLE TEXT]"
Visual Style: [STYLE]
Layout: [LAYOUT TYPE]
Format: [ASPECT RATIO]
```

## Visual Styles

**Educational / Friendly:**
- Paper Cutout: construction paper collage look
- Claymation / Plasticine: 3D tactile, Wallace & Gromit style
- Kawaii / Cute Vector: rounded edges, pastel colors
- Storybook Watercolor: soft painted textures
- Chalkboard Art: white chalk on green/black
- Pixel Art (8-Bit): retro gaming nostalgia

**Technical / Professional:**
- Isometric 3D: video game map style, processes
- Blueprint / Schematic: white lines on blue
- Da Vinci Notebook: renaissance sketch, scientific
- UI/UX Wireframe: app blueprint style
- Dashboard: analytics screen with numbers

**Stylized:**
- Cyberpunk / Neon: dark + bright neon accents
- Graphic Novel / Comic Book: bold outlines, flat colors
- Vintage Science Poster: muted, aged paper, fine lines
- Pop Art (Warhol): high contrast, bold, dots
- Corporate Memphis / Flat Art: tech company style

**Specialized:**
- Subway / Transit Map: journey, connections
- IKEA Manual: wordless step-by-step
- Knolling (Flat Lay): objects at 90° angles, overhead
- Origami / Paper Folding: geometric, clean

## Layout Types

**Linear:**
- Horizontal Timeline: history, biography
- Step-by-Step Flow: recipes, experiments, processes
- Winding Roadmap: journey through topic

**Comparison:**
- Split Screen (Versus): instant contrast
- Comparison Matrix: multiple items, same criteria
- Before and After: cause and effect
- Venn Diagram: compare and contrast

**Hierarchical:**
- Pyramid: foundation to peak (Maslow, food pyramid)
- Funnel: filtering process (bill→law, sales)
- Iceberg: visible vs. invisible (10% above, 90% below)

**Radial / Connected:**
- Hub and Spoke: core topic + attributes
- Tree / Branching Map: genealogy, taxonomy
- Concentric Circles: layers (Earth, proximity)

**Grid-Based:**
- Bento Grid: tidy boxes, modular
- Periodic Table Grid: items by type/family
- Comic Strip: narrative in scenes
- Jigsaw: pieces forming whole

**Spatial:**
- Isometric Map: 3D game world style
- Cross-Section (Cutaway): inside something solid
- Anatomical Call-out: labeling parts of whole
- Exploded View: parts hovering, showing assembly

## Examples

**Science — Water Cycle:**
```text
Create an educational infographic for Elementary Science.
Topic: The Water Cycle.
Content: Evaporation, Condensation, Precipitation, Collection.
Visual Style: Bright, colorful, 3D claymation style.
Layout: Circular flow diagram with arrows clockwise.
```

**History — Timeline:**
```text
Create an educational infographic for High School History.
Topic: Timeline of Ancient Egypt.
Content: Old Kingdom (Pyramids), Middle Kingdom (Arts), New Kingdom (Tutankhamun).
Visual Style: Papyrus texture, hieroglyphic icons, gold/sand palette.
Layout: S-curve roadmap flowing top to bottom.
```

**Literature — Iceberg:**
```text
Create an educational infographic for Sociology class.
Topic: Surface Culture vs. Deep Culture.
Content: Above water (Food, Flags, Festivals). Below water (Body Language, Beliefs, Etiquette).
Visual Style: Paper Cutout Style, textured construction paper.
Layout: Iceberg diagram, tip = 10%, submerged = 90%.
```

**Comparison — Matrix:**
```text
Create an educational infographic for Elementary Science.
Topic: Inner vs. Outer Planets.
Content: Compare across Surface Type, Size, Rings.
Visual Style: Kawaii/Cute Vector, pastel colors.
Layout: Comparison Matrix grid.
```

## Text-First Hack

For dense or complex copy, generate the text FIRST, then ask for the image:
1. Draft and verify the exact copy, numbers, and hierarchy.
2. Quote every string verbatim in the image prompt.

This produces sharper, cleaner typography than inventing copy and layout simultaneously.

## Font Control

Describe typography style, name standard/web fonts, or attach a type specimen:
- `"Bold, white, sans-serif font"`
- `"Google Sans Display, warm white (#FAF5EE)"`
- `"Century Gothic 12px font"`
- `"Flowing, elegant Brush Script"`
- `"Heavy, blocky Impact font"`
- **NB3 Specimen swap:** `"Re-set only the headline words 'NEXT' and 'RISE' in image 1 to match the slab-serif specimen in image 2."`

## Multilingual / Localization

Supports 100+ languages. Three approaches:

**Direct:** Write prompt in target language so text renders natively.

**Translate:** Write prompt in one language and quote every translated string (critical for brand/product terms):
```text
Localize all English text on this slide into Spanish ("PLATAFORMA CLOUD · 2026", "LANZA MÁS RÁPIDO. CERO CAÍDAS."). Keep layout, typography weight, and imagery identical. Change nothing else.
```

**Multi-language in one image:**
```text
Line 1: "GLOW" in Brush Script
Line 2: "10% OFF" in Impact font
Line 3: "Your First Order" in Century Gothic
Then translate all text into Korean and Arabic.
```

## Tips

- **Provide your own content:** paste article excerpts, video transcripts, or attach a PDF/YouTube link (Nano Banana) — more accurate than search alone.
- **Sketch-to-Image:** draw a messy layout sketch on paper and upload with `"Follow the exact layout from attached image."`
- **Iterative editing:** `"Leave everything else identical, change only [X]. Change nothing else."`

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
