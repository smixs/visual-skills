# Model Selection — Nano Banana vs. GPT Image

This skill writes prompts for two model families — **Nano Banana** (Google Gemini: `NB3`, `NB2.1`, `NB2`, `NB2 Lite`, `NBP`) and **GPT Image** (OpenAI: `2.6` and `2.5` `Flare` / `Sunburst`). Both families are actively used across versions; pick the exact family and tier that fits the task, API surface, and budget.

## TL;DR — Task-to-Model Router

| Task | Best Model |
|------|------------|
| **General default** (photoreal, design, text, edits, consistency) | **Nano Banana 3** (`gemini-nano-banana-3`) or **GPT Image 2.6** (`flare` / `sunburst`) |
| **3–6 PNG layer decomposition & text-to-parallax layers** | **Nano Banana 3** *(exclusive)* |
| **Editable layered SVG with embedded high-res photo layers** | **Nano Banana 3** (`task: "svg_layering"`) |
| **Clean standalone vector SVG (logos, icons, flat marks)** | **GPT Image 2.6** (`output_format: "svg"`) or **Nano Banana 3** (`svg_layering`) |
| **Looping animated GIFs (2–16 frames, mascots, reactions)** | **GPT Image 2.6** (`output_format: "gif"`) *(exclusive)* |
| **Transparent RGBA cutouts & alpha-preserving edits** | **Nano Banana 3** (`background: "transparent"`) or **GPT Image 2.6** |
| **Dense visual perception (segmentation, metric depth, 3D normals)** | **Nano Banana 3** *(exclusive — lossless PNG, see [visual-perception.md](visual-perception.md))* |
| **Direct lossless-composition upsampling to 2K / 4K / 8K** | **Nano Banana 3** (`task: "upscale"`) *(exclusive)* |
| **Markup-guided edits (drawn circles / overlays)** | **Nano Banana 3** (2-image clean+marked) or **GPT Image 2.6 / 2.5** (`markup` PNG overlay) |
| **Hard binary PNG mask edits** | **Nano Banana 3** (`base_image` + `mask`, up to 2K) or **GPT Image 2.6 / 2.5** (alpha mask) |
| **Real places, species, or live data (Web + Image Search grounding)** | **Nano Banana 3** / **NB2.1** / **NB2** |
| **Video (MP4 / YouTube) or PDF as input** | **Nano Banana 3** / **NB2.1** / **NB2** / **NB2 Lite** |
| **Extreme aspect ratios (`1:8`, `8:1`, `1:4`, `4:1`)** | **Nano Banana 3** / **NB2.1** / **NB2** *(GPT Image max is 3:1)* |
| **Strict brand Color Control & Font Control / 5-slot UI mockups** | **GPT Image 2.6 Sunburst** (or **2.5 Sunburst**) |
| **Fastest interactive iterations (~6s at `quality: low`)** | **GPT Image 2.6 Flare** (`quality: low`, `complexity: low`) |
| **Responses API or OpenAI Batch API workflows** | **GPT Image 2.5** (`flare` / `sunburst`) *(2.6 is Image API only)* |
| **Strong stylization / lower-cost everyday 1K–4K Gemini runs** | **Nano Banana 2.1** (`gemini-nano-banana-2.1`) |
| **Ultra-cheap `0.5K` (512px) exploratory drafts** | **Nano Banana 2** (`gemini-3.1-flash-image`) *(only NB with 0.5K)* |
| **Fast 1K Gemini drafts (~4s)** | **Nano Banana 2 Lite** (`gemini-3.1-flash-lite-image`) or **NB3 Batch 1K** |
| **15–16 reference images in one frame** | **GPT Image 2.6 / 2.5** (up to 16; Nano Banana max is 14) |
| **Interleaved text + images (stories/guides) or 3 explicit style refs** | **Nano Banana Pro** (`gemini-3-pro-image`) |

## Full Model Lineups (Keep Older Versions Accessible)

### Nano Banana Family (Google)
- **Nano Banana 3** (`gemini-nano-banana-3`, Dec 2026) — Flagship default: native alpha, 3–6 PNG layers, layered SVG, hard masks, 8K direct upsampling, dense visual perception, Web+Image grounding, video/PDF input.
- **Nano Banana 2.1** (`gemini-nano-banana-2.1`) — Lower-cost everyday 1K–4K tier (`minimal` / `medium` / `high` thinking), strong stylization (1098 Elo vs. NB3 1040 on DeepMind's eval), no layers/alpha/SVG/8K.
- **Nano Banana 2** (`gemini-3.1-flash-image`) — Previous-gen workhorse; still useful as the **only Nano Banana tier with `0.5K` (`512px`)** ultra-cheap drafts.
- **Nano Banana 2 Lite** (`gemini-3.1-flash-lite-image`) — Fastest 1K-only draft model (~4s); no search grounding or multi-reference consistency.
- **Nano Banana Pro** (`gemini-3-pro-image`) — Always-on `high` thinking; still useful for **interleaved text+image** generation and up to **5 character + 3 dedicated style references**.

### GPT Image Family (OpenAI)
- **GPT Image 2.6 Flare** (`gpt-image-2.6-flare`, Nov 2026) — Fast default (~50% faster, down to ~6s at `quality: low`), adds `complexity`, native `svg`, looping `gif`, and `markup` overlay edits. Image API only (`generations` / `edits`).
- **GPT Image 2.6 Sunburst** (`gpt-image-2.6-sunburst`, Nov 2026) — Base flagship for dense detail, layout precision, and edit consistency; same new 2.6 features and same token rates as Flare. Image API only.
- **GPT Image 2.5 Flare & Sunburst** (`gpt-image-2.5-flare`, `gpt-image-2.5-sunburst`, Sep 2026) — Same token pricing and 5-slot prompting rules as 2.6, supports `markup` overlays, and **remains required for Responses API tool calls and Batch API**.
- **GPT Image 2** (`gpt-image-2`) — Legacy migration tier; `gpt-image-1` / `1.5` / `1-mini` / `chatgpt-image-latest` / `dall-e-*` are retired or deprecated.

## Where Each Family Wins (Verified Facts & Benchmarks)

### Nano Banana 3 wins on
- **Production layers & compositing.** 3–6 full-canvas registered PNG layers (Elo 1109 vs. 997 for GPT-Image-2.5 Sunburst), layered SVG with embedded high-res photo rasters (1093 vs. 994), direct upsampling up to **8K** (~67 MP).
- **Character & product consistency across long chains.** Character Consistency (1053 vs. 1016), Product Consistency (1053 vs. 1003), Precise Edit (0.824 vs. 0.794), World Knowledge (0.776 vs. 0.738), Agentic Thinking (0.601 vs. 0.450).
- **Promptable Dense Visual Perception.** Zero-shot 2D segmentation (beats SAM 3 / HQ-SAM across 6 benchmarks), steerable metric depth, and 3D surface normals via plain text + lossless PNG.
- **Multimodal inputs & extreme ratios.** Live Web + Image Search grounding, Video/PDF inputs, and `1:8`–`8:1` aspect ratios.

### GPT Image 2.6 / 2.5 wins on
- **Looping animated GIFs.** Native 2–16 frame GIF generation and editing (`output_format: "gif"`), turning a prompt or sketch directly into an animated mascot, reaction, or storyboard loop.
- **Standalone vector SVGs & decoupled `complexity`.** Clean vector path SVGs (`output_format: "svg"` with optional `svg.reasoning.effort`), plus independent `complexity` (`low` / `medium` / `high`) vs. `quality` (`low`–`max`) tuning so focused edits stay fast and locked at `complexity: low`.
- **Strict Color Control, Font Control & UI layouts.** On DeepMind's Dec 2026 Model Card, GPT-Image-2.5 Sunburst still edges out NB3 on Color Control (1146 vs. 1033) and Font Control (1045 vs. 1034); 2.6 adds faster Flare turnaround (~6s at `low`) and strong ad/dashboard label reproduction.
- **Up to 16 reference images** without Nano Banana's 10-object / 4-character split, and **Responses API / Batch API** integration on 2.5.

## Prompt Syntax Differences

| Aspect | Nano Banana (`NB3` / `2.1` / `2` / `Pro`) | GPT Image (`2.6` / `2.5`) |
|--------|-------------------------------------------|---------------------------|
| Prompt style | Narrative prose (1–2 paragraphs) + Keep Clause | Labeled 5-slot template (Scene / Subject / Important Details / Use Case / Constraints) |
| Camera / lens specs | **NB3 understands Photographer's Brief** (`6x7`, `24mm`/`50mm`/`85mm`/`105mm`, film stock). **NB2/Lite ignore numbers** — describe optical look in words. | High-level look (`50mm feel`, natural grain) |
| "Stunning / epic / masterpiece" | Noise — replace with physical facts | **Anti-slop**: actively degrades output |
| Text in image | Quoted `"..."` + font name or type-specimen ref + `2K` + `thinking_level: high` (or `svg_layering`) | Quoted `"..."` or ALL CAPS + `"exactly once, no extra text"` + `quality: high` |
| Negative framing | Positive framing; negatives work for exclusions (`no logos, no watermarks`) and removals | Positive framing + explicit `Constraints` slot |
| Complex scenes | Step-by-step prose, JSON for 5+ elements, or layer decomposition | 5-slot sections + `complexity: high` (on 2.6) |
| Editing | Keep Clause (`"Keep X identical. Change nothing else."`) → 2-image visual markup → binary PNG mask (NB3) | `Change / Preserve / Constraints` (repeat Preserve every turn) + `complexity: low` (on 2.6) + `markup` overlay or alpha `mask` |
| Multi-reference | Up to 14 (10 objects + 4 characters on NB3/2.1/2; 6 + 5 + 3 style on NBP) | Up to 16, indexed with explicit roles |
| Quality / planning levers | `thinking_level`: `minimal` / `medium` / `high` + `image_size` (`0.5K`–`8K`) | `quality`: `low` / `medium` / `high` / `xhigh` / `max` + `complexity`: `low` / `medium` / `high` (2.6) |

## Cost Reference (API)

| Model | Standard Cost | Notes |
|-------|---------------|-------|
| **Nano Banana 3 (1K)** | **$0.0336/img** (1,120 tok) | Batch −50% ($0.0168). Default drafts & edits |
| **Nano Banana 3 (2K)** | **$0.0504/img** (1,680 tok) | Batch −50% ($0.0252). Recommended for dense text, layers, SVG, perception |
| **Nano Banana 3 (4K)** | **$0.113/img** (3,780 tok) | Batch −50% ($0.0567). Print & hero assets |
| **Nano Banana 3 (8K)** | **$0.3402/img** (11,340 tok) | Batch −50% ($0.1701). ~67 MP; upscale from ≥2K |
| Nano Banana 2 Lite | ~$0.034/img | 1K only, ~4s |
| Nano Banana Pro | ~$0.15/img | Interleaved output, up to 3 style refs |
| **GPT Image 2.6 & 2.5** | **$30 / 1M output tok** ($5 text in, $8 image in) | Same token rates for Flare & Sunburst (2.6 and 2.5). Typical 1K image: ~$0.01 (`low`), ~$0.024 (`medium`), ~$0.05–$0.09 (`high`), ~$0.16 (`xhigh`), ~$0.36 (`max`). No Batch discount on 2.6 yet. |

*NB3 thinking tokens bill separately at text output rates ($7.50 / 1M Standard); `task: "upscale"` bills 0 thinking tokens. GPT Image 2.6 `complexity` and `markup` carry no separate fee; `output_format: "svg"` bills both the reference image tokens and SVG author tokens.*

> This skill does not invoke generation — it outputs the prompt plus the exact model/parameter header.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
