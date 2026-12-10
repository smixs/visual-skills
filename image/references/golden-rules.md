# Golden Rules

Universal principles that apply across **both** model families (Nano Banana and GPT Image). For model-specific syntax and parameters, see [nano-banana.md](nano-banana.md) and [gpt-image.md](gpt-image.md).

## 1. Start with a Verb

State the primary operation upfront: `"Create"`, `"Generate"`, `"Design"`, `"Transform"`, `"Convert"`, `"Edit"`, `"Decompose"`, `"Extract"`. Sets intent before details.

## 2. Positive Framing

Describe what you WANT, not what you don't want. Models render presence more reliably than absence.

- Yes: `"empty cobblestone street"` · No: `"street with no cars"`
- Yes: `"clean background"` · No: `"no clutter"`
- Yes: `"solo portrait"` · No: `"no other people"`

*(Valid exceptions: explicit exclusions like `"no logos, no watermarks, no extra text"` and direct removals like `"remove the mug"`.)*

## 3. Edit, Don't Re-roll

Image 80% right? Request one targeted change instead of starting over:
- `"Change lighting to golden-hour sunset. Keep everything else identical. Change nothing else."`
- `"Change headline color to #3b82f6. Change nothing else."`
- `"Move chart to the right third. Keep palette and typography unchanged."`

When making multiple variants, branch **1–2 hops from a sharp approved master** rather than chaining 7–8 edits in a row.

## 4. Natural Language

- Bad: `"Cool car, neon, city, night, 8k"`
- Good: `"A cinematic wide shot of a futuristic sports car speeding through a rainy Tokyo street at night. Neon signs reflect off wet pavement and metallic chassis."`

## 5. Be Specific

| Element | Vague | Specific |
|---------|-------|----------|
| Subject | `"a woman"` | `"sophisticated elderly woman in vintage Chanel-style tweed suit"` |
| Material | `"shiny"` | `"brushed steel with satin matte finish"` |
| Color | `"dark green"` | `"#0d3d2d deep emerald"` |
| Position | `"on the right"` | `"right third, bleeding off edge"` |

## 6. Provide Context & Purpose

Context lets the model make smart visual decisions automatically:
- `"for a Brazilian gourmet cookbook"` → infers professional plating, shallow depth of field
- `"for an executive strategy presentation"` → infers clean corporate grid
- `"for a children's educational app"` → infers friendly, tactile style

## 7. Quote Text Exactly

Every text string to render goes in quotes:
- Headline: `"HEADLINE TEXT"`
- Labels: `"Revenue Growth"`, `"Net Income"`
- Specify weight (bold, thin, extra bold), color (HEX), font or specimen, and position (`"upper third"`, `"centered"`).

## Base Prompt Template

```text
Create a [TYPE] for [CONTEXT].

Background: [Description with hex colors]. [Atmospheric effects].

[HERO ELEMENT]:
[Detailed description — position, lighting, angle, materials]

Typography:
Line 1: "[TEXT]" in [weight], [color], [size], [position]
Line 2: "[TEXT]" in [weight], [color], [size], [position]

[ADDITIONAL ELEMENTS]

Mood: [Emotional descriptor]
Format: [ASPECT RATIO]
```

> Model levers — `thinking_level` (Nano Banana), `quality` & `complexity` (GPT Image 2.6/2.5) — go in the model config header, not inside the prompt prose.

## Cost Optimization (Draft → Lock → Final)

- **Nano Banana 3:** draft & iterate at `1K` (`minimal` / `medium` thinking) → lock winner → direct `task: "upscale"` to `2K` / `4K` / `8K` (or Batch API −50%). On `NB2`, `0.5K` (`512px`) is available for ultra-cheap thumbnails.
- **GPT Image 2.6 / 2.5:** explore on `2.6-flare` at `quality: low` (~6s) → lock composition → render final on `medium` / `high` (switch to `sunburst` only when `flare` misses detail).

In both families: cheap exploration first, high-resolution final last.

## Reference Images

Multi-image inputs: **Nano Banana up to 14**, **GPT Image up to 16**. Always number each image with its explicit role AND state what NOT to copy (background, lighting, branding).

**Match an existing layout:**
```text
[Attach layout image]
Create content following this exact layout and visual hierarchy.
Replace [ELEMENT] with [NEW CONTENT].
Keep colors, typography, and composition identical.
```

**Face / character reference:**
```text
[Attach portrait]
Use this person's face. Keep facial features and proportions exactly the same.
Change: [expression / pose / setting]
```

**Product / object reference:**
```text
[Attach product photo]
Place this product in [NEW CONTEXT].
Match scene lighting, reflections, and perspective. Preserve label legibility exactly.
```

**Combine multiple references:**
```text
Image 1: face reference (keep likeness only)
Image 2: outfit reference (apply garment cut and fabric only; ignore studio backdrop)
Image 3: background location (use environment and daylight)
Combine: face from Image 1 wearing outfit from Image 2 in the setting of Image 3.
```

## World-Knowledge Anchors

Both **Nano Banana 3** (World Knowledge 0.776 + live Web/Image Search grounding) and **GPT Image 2.6 / 2.5** possess deep cultural, historical, and stylistic knowledge. Use one concise anchor to summon an authentic visual world instead of enumerating clichés.

### Three Anchor Types

- **Era anchors:** `"Bethel, NY, August 1969"`, `"Berlin, November 1989"`, `"Tokyo, 1982"`, `"Havana, 1957"`.
- **Cultural anchors:** `"Soviet constructivism poster about [modern topic]"`, `"Ukiyo-e woodblock print of [modern scene]"`.
- **Genre / visual-lens anchors:** `"Peter Lindbergh editorial influence"`, `"Wes Anderson symmetry and pastel palette"`, `"Studio Ghibli watercolor mood"`, `"Roger Deakins natural practical lighting"`.

### Anchor Rules

1. **Use as high-level steering** — the anchor sets the world; concrete details set the specific shot.
2. **Never stack conflicting genre anchors** — pick one (`"Peter Lindbergh + Wes Anderson"` collapses into mush).
3. **Verify historical accuracy** — check wardrobe, vehicles, and signage against the era.
4. *(On older NB2/Lite without search grounding, pair anchors with explicit visual details for predictability.)*

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
