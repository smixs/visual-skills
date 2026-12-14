# Style Roulette for still images

Run the bundled script for `random` or `рандом`. A real draw gives unrelated briefs a chance to use different materials, compositions and colors.

## Draw a direction

Work from the directory containing this skill’s `SKILL.md`. Check that Python 3 and `scripts/style-roulette.py` are available. The script uses the Python standard library. If the runtime or script is missing, or the command fails, report the problem and stop the draw. Never present a hand-picked style as a random result.

```sh
python3 scripts/style-roulette.py --json
```

| Brief | Option |
|---|---|
| One fresh direction | Use the default draw of medium, visual language and palette. |
| More control over texture and composition | Add `--deep` for a second material and frame geometry. |
| Several alternatives | Add `--count 3` for three independent draws. Use the requested count, in batches of up to 20. |
| Three cues drawn from one pool | Add `--flat`. |
| Historical styles | Add `--vintage`. |
| User-supplied style list | Add `--from-file PATH` with at least three entries in a JSON array or one per line. |

Choose one mode per run. A single draw returns an object. Multiple draws return an array.

## Write the prompt

1. Read `axes` and, when present, `css_tokens`. Ignore the entropy key and the example scaffolds. Those examples assume textless artwork and can introduce web layout instructions.
2. Translate the draw into visible details. Describe the material of the subject, the arrangement of shapes and the roles of the colors. Preserve the requested subject, exact copy, aspect ratio, brand colors and other fixed constraints.
3. For example, a translucent resin draw with a cobalt ground and a lime accent could turn a bicycle wheel into a clear cast rim with a single lime spoke against cobalt. Keep the title if the brief calls for one.
4. Name the direction in one line and write the model-specific image prompt. For a series, reuse the chosen values. For alternatives, give each direction its own prompt.
