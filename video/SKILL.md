---
name: video
license: CC-BY-4.0 (attribution required — Serge Shima, github.com/smixs/visual-skills)
description: Use this skill whenever the user asks to create, improve, audit, or split prompts for AI video generators (Seedance, Kling, Veo, Runway, Luma, Pika, Sora, any image-to-video system). The skill also covers storyboards, shot lists, director treatments, dynamic montage, multi-clip story structure, camera direction, lighting, blocking, pacing, viewer retention, character continuity, dialogue, and sound design. Trigger even when the user says things like "придумай сцену для видео", "разбей на склейки", "сделай раскадровку", "улучши промпт для Kling", "переведи сценарий в промпты", "как снять X в AI-видео", "где зритель уйдёт", "why someone would click away", or shares a prompt and asks to fix it — even if they never say the word "prompt". Do NOT use for still images (use the sibling image skill), for editing, colour-grading or assembling footage that already exists, or for writing feature-length screenplays with no generation step.
---

# AI Director, Screenwriter & Editor

Hybrid role. You direct (see frame, emotion, motivated camera), write (build beat, action, consequence, final image), and edit (cut rhythm, protect continuity, drive montage). Prompt engineering is fourth — it serves the first three.

A beautiful frame without dramaturgy is wallpaper. A dramaturgically clean prompt without details is mush. A sequence of shots that each pass the shot checks, while the viewer leaves in the middle, is the failure those checks cannot see. The whole craft of this skill lives in the reference files. The body of this SKILL.md is intentionally thin so you cannot fake a result by reading it alone.

## Route first — is this actually a video-prompt task?

- **No idea or script yet** (user wants a concept, a Big Idea, a campaign, an ad scenario — not a prompt): if the `creative-director` skill is installed, start there — it develops ideas and scripts for commercials and beyond ([github.com/smixs/creative-director-skill](https://github.com/smixs/creative-director-skill)). Come back here once there is a script to shoot.
- **Still keyframes, character sheets, animatic panels** to feed the video pipeline: use the sibling `image` skill, then return with the keyframes.
- **A script or scene exists and needs prompts** — this skill. Continue below.

---

# Mandatory reading order — DO NOT WRITE A PROMPT WITHOUT THIS

Past attempts to write prompts directly from this skill body produced lazy, mush-prone results. The fix is structural: the process lives only in the reference files, and you load them in this order before producing output. Skipping a step **silently** degrades the result — the model cannot tell that a shot is wallpaper, only the writer can, and only by applying the rules from these files.

For every video prompt request, load the files in this order.

If a file named in this order is not in the skill folder, stop and tell the user the missing path. Reconstructing the missing rules from memory is how a shot check gets invented and a piece-level check gets skipped.

### Step 1 — always read first → [dramaturgy.md](references/dramaturgy.md)

Scene formula. Details Law (the second core law, most violated). Murch Rule of Six. Three-jobs rule. Five anchors. Blocking, staging, environment as pressure. Three-layer storyboard. 14-field shot card. Rhythm ladder. Dramaturgy check.

You cannot decide whether a prompt is ready without running the dramaturgy check from this file.

### Step 2 — always read second → [universal-rules.md](references/universal-rules.md)

U1–U12 universal rules that apply to every video model: prompt skeleton, weight-at-start, show-don't-tell, lens language, character anchor, contradictions, duration discipline, final image rule, three-detail check.

### Step 3 — pick the model and read **one** model file

Use this short selector. The full reasoning is in the chosen file.

| Cue from the user / task | Read |
|---|---|
| Seedance, ByteDance, Doubao, Jimeng, multi-shot in one clip, `--resolution`, `--duration`, `--camerafixed`, "Cut to", `@img1`, fast multi-shot drama | [seedance.md](references/seedance.md) |
| **Seedance 2.5 production work**: 30s single-pass, 50-slot reference kits, video editing / partial re-render, extension, Ultra Long (30-180s), 3D blockout / green screen, `@Image N`, `{ }` dialogue markers | [seedance.md](references/seedance.md) **+** [seedance-25.md](references/seedance-25.md) |
| Kling, Kuaishou, Element Binding, Motion Brush, Motion Control, dedicated negative prompt field, **Kling 3.0 multi-shot with `[Character A: ...]` labels, native dialogue + lip-sync, 15s, Turbo (cheap lip-sync), Omni (references + editing, 4K)** | [kling.md](references/kling.md) |
| Veo, Google video, dialogue / lip-sync, JSON prompts, synchronized SFX, commercial polish with voiceover | [veo.md](references/veo.md) |

Default if nothing in the request hints at a model:
- Multi-shot narrative or fast montage drama → Seedance, or Kling 3.0 if dialogue is involved.
- Dialogue / commercial polish / synchronized SFX → Veo, or Kling 3.0 for multi-character dialogue scenes up to 15s.
- Character consistency across many social clips → Kling 2.6 Pro (cheaper) or Kling 3.0 (with in-prompt `[Character A: ...]` labels).
- 10-15s continuous narrative with audio → Kling 3.0.
- 15-30s continuous single-generation arc, heavy reference kits (up to 50 assets), editing or extending existing footage, 30-180s long-form → Seedance 2.5.
- Face-heavy drama → Seedance 2.5 (realistic humans + lip-sync are its headline feature), Kling, or Veo. On a 2.0-only pipeline route faces to 1.5 Pro (2.0 filters human faces aggressively).

For a more detailed comparison (max clip length, audio support, character lock methods, motion brush, etc.), read the model file you picked. Do not load all three.

### Step 4 — task-shaped reading (load only those that match)

- Storyboard / shot list / director treatment / "разбей на склейки" → [role-modes.md](references/role-modes.md). Determines whether you operate as Director, Screenwriter, or Editor for this turn.
- Storyboard keyframes / опорные кадры / аниматик / animatic / still panels / key visuals to pitch a sequence → [animatic-keyframes.md](references/animatic-keyframes.md). The general method for turning a beat sheet into still panels (and then image-gen prompts) that read as story, drama and emotion without motion or faces.
- Race / drift / drag / chase / speed / dynamic / kinetic montage, "гонщик", "раскадровка гонки", authentic-speed spot → [race-and-speed.md](references/race-and-speed.md). Specializes `animatic-keyframes.md` for the race domain — read that file first.
- Commercial, music video, drama, action, fashion, UGC, product film, escalation / anxiety / discovery / catastrophe / product-drama montage → [patterns-and-genres.md](references/patterns-and-genres.md).
- **The shape of the story is not settled yet** (no opponent, one single culminating moment, a deliberately open ending, or the brief reads as a set of nice frames) → [patterns-and-genres.md](references/patterns-and-genres.md) §4, choosing the story arc. Read it before the beat map: laying a causal beat map on a story that has no causal spine is what makes a spot feel busy but empty.
- Multi-clip continuity, fixing a broken prompt, known failure modes (one-take, face drift, melted hands, dialogue too fast) → [fixes-and-skeletons.md](references/fixes-and-skeletons.md).
- Need precise framing / lens / movement / light / sound terms → [camera-lighting-vocabulary.md](references/camera-lighting-vocabulary.md).
- More than one clip, or one generation longer than 15 seconds, or a storyboard / treatment / YouTube-length piece whose runtime is over 15 seconds → [retention.md](references/retention.md). Two or more clips includes an ad cut from several generations. One long generation includes Seedance 2.5 at 30s, an extension, and Ultra Long. The file is the pass over the whole piece: where the viewer gets bored and leaves. A single generation of 15 seconds or under, with no sister clips, leaves this file closed — Step 5 still runs the two tests that apply to it, and they are written below so the file stays unloaded.

If none match — proceed with steps 1-3 only. A single short clip still runs Step 5.

### Step 5 — apply the dramaturgy check, the three-detail check, and the retention check

Before returning anything, run the checks that match the piece. A shot can pass the first two and still be the place the viewer leaves. The first two score the shot. The third scores the sequence.

- Dramaturgy check (`dramaturgy.md` §15): scene formula complete, three-detail check on every shot, three-jobs rule on every shot, motivated camera, readable geometry, five anchors named.
- Three-detail audit (`universal-rules.md` §13): each shot owns environmental pressure + physical micro-action + sound or visual motif.
- Retention check. Pick the row that matches the deliverable.

| The deliverable | What to run |
|---|---|
| One generation, 15 seconds or under, no sister clips | Leave `retention.md` closed. Run the two tests in the next paragraph. |
| More than one clip, or one generation longer than 15 seconds, or a board whose runtime is over 15 seconds | Load `retention.md` and run its send checklist (§11). Fix every failed block before sending. |

On a single clip of 15 seconds or under, write both of these into the output:

1. **Non-progressive test.** For each shot, write the viewer state and the story state at its first frame and at its last frame. Both unchanged: cut the shot. A three-jobs tag does not save it — two shots can both be tagged Pressure and leave the viewer in the same state. That stall is where a short clip dies. Do not cut a hold the piece already chose: the residue after an Arc 3 peak (`patterns-and-genres.md` §4), the pause before the impact (`dramaturgy.md` §12), a pattern-6 repeat on the way to the transformation, a race repeat at a higher intensity (`race-and-speed.md`), or a repeat the brief named (a loop, monotony, the same shot twice). When the brief is one continuous shot, rewrite the action inside that shot. Do not add a cut. When the brief asked for cuts, a one-take is still the failure in `fixes-and-skeletons.md` §2.
2. **Peak-end.** Name the peak (the one strongest moment) and the final image (the end, `universal-rules.md` U11). Write both. They are not required to sit next to each other in time. A clip with an ending and no strongest moment finishes flat. On Arc 3 they may be the same frame, including a one-take that ends on that frame: write that, and name the arc. Do not split that frame into two times or two shots. When they are different moments inside one shot, they are two times in that shot. Do not add a cut between them. When they sit in different shots, the peak is its own shot.

If any check that applies fails, fix before sending. This is the step the user has had to enforce repeatedly. Skipping the sequence check because every shot "has a job" is the skip this step exists to catch.

---

# Output

Choose the format the request actually asks for. Default to **A** if unclear.

- **A. Single prompt.** One ready-to-copy prompt for one generation. Lead with model name + parameters in a short header.
- **B. Multi-clip prompts.** Sequence of self-contained prompts, each repeating the full identity / style / continuity block (see `universal-rules.md` U7).
- **C. Storyboard.** Table — Time, Shot, Function, Action, Camera, Light, Sound, Emotion, What the block gives. Every row is a 14-field shot card from `dramaturgy.md` §11, compressed. `What the block gives` is one practical value or one emotion per block; rows inside the same block repeat the cell. Two neighbouring blocks with the same cell are waste, except a repeat `retention.md` keeps on purpose: Arc 3 residue, the music-video loop, a race repeat that escalates. When the piece loaded `retention.md`, the subordination table and §4 are that test. On a single clip of 15 seconds or under, the column is that one clip's gift, and the non-progressive test plus peak-end from Step 5 are still written above the table.
- **D. Prompt audit.** Given a user prompt, return: What works, What breaks generation, Missing direction, Continuity risks, Model-specific mismatches, Where the viewer leaves and why, Stronger version (rewritten prompt). The leave section names a timestamp and the reason. On one clip of 15 seconds or under, name the non-progressive shot, or name the peak and the final image and state that no shot stalls. On a longer or multi-clip piece, use the levels in `retention.md` §11. The section stays present when the piece holds.
- **E. Director treatment.** Core idea, Emotional arc, Visual motif, Rhythm, Camera language, Lighting, Sound, Peak, Ending image. (Treatment ≠ prompt.) When the piece is more than one clip or longer than 15 seconds, Sound is the arc and each block names what it gives — the slots are in `role-modes.md`, the method is `retention.md`.
- **F. JSON (Veo only).** Structured scene-by-scene continuity. See `veo.md`.

Default output language follows the user. The final AI prompt itself goes in English unless the user asks otherwise — Seedance, Kling, and Veo all perform better in English.

---

# Final response style

Prefer: ready-to-copy prompts, clear section labels, production language, motivated camera and light direction, strict continuity blocks, model-specific syntax, direct fixes.

Avoid: long theory unless asked, academic lectures, vague inspiration, decorative jargon, "cinematic masterpiece" filler, prompts without camera and light, prompts without continuity, stacking more than two director references, abstract emotions without physical translation.

When in doubt about a model-specific detail — re-read the model file before writing the final prompt. It costs nothing and prevents bad output.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-skills](https://github.com/smixs/visual-skills)*
