#!/usr/bin/env python3
"""Cryptographic Style Roulette for breaking LLM/image-model mode collapse.

Default pool is 100% Contemporary (zero vintage/sepia/historical-era bias):
  default       3 Contemporary Visual Axes:
                  Axis 1: Contemporary Craft & Object Medium
                  Axis 2: Contemporary Studio & Brand Grammar
                  Axis 3: High-Impact Contemporary Color Direction
  --deep        5 Pure Contemporary Visual Axes (zero typography axis):
                  + Motion-Ready Spatial Frame Geometry + WCAG-Verified Hex Tokens
  --flat        3 random draws from the unified 104-item Contemporary catalog
  --vintage     Switch catalog to historical Fine Art x CARI (1950s-1990s) x Classic Print Schools
  --from-file   3 cryptographic draws from a custom JSON array or newline-delimited file
"""

from __future__ import annotations

import argparse
import json
import secrets
import string
import sys
from pathlib import Path
from typing import Any

RNG = secrets.SystemRandom()
ALPHANUM = string.ascii_letters + string.digits

# ---------------------------------------------------------------------------
# DEFAULT 100% CONTEMPORARY POOLS (Zero retro dates, zero aged/sepia paper)
# ---------------------------------------------------------------------------

CONTEMPORARY_MEDIA: list[str] = [
    "Matte cast-vinyl 3D designer art-toy figures with crisp closed silhouettes",
    "Machined matte-anodized silver aluminum hardware paired with translucent fluorescent acrylic blocks",
    "Die-cut 3D glossy-and-matte sticker objects with crisp white cutout borders and clean drop shadows",
    "Tactile soft-touch claymorphic 3D miniature icons & characters with smooth studio shading",
    "Sculptural liquid-chrome 3D ribbons, rings & glossy spheres against razor-sharp flat vectors",
    "Bold flat geometric pop-vector color-blocking paired with one glossy 3D focal token",
    "Smoked translucent polycarbonate shell revealing bright red-orange LED dot-matrix patterns",
    "Crisp isometric modular 3D toy-blocks & precision snap-fit components",
    "Dichroic optical glass prism refracting crisp vivid color bands on a clean studio stage",
    "Contemporary macro studio object photography isolated cleanly over flat graphic fields",
    "Kinetic monoline vector tracks & technical callouts paired with solid 3D floating tokens",
    "High-contrast matte ceramic & brushed titanium 3D geometric primitives",
    "Vibrant modern airbrush gradient locked strictly inside razor-sharp geometric vector masks",
    "Clean gallery-white layered crisp architectural paper-cut planes in electric contemporary hues",
    "Inflated satin-matte 3D pill & torus sculptures floating cleanly in open space",
    "Precision modern CAD wireframe cross-section accented with vivid solid color fills",
    "Contemporary colorful acrylic & powder-coated steel mobile sculptures",
    "Crisp two-tone modern screenprint geometry with electric neon spot-ink accents",
    "Tactile silicone keypad & modular synth button craft with crisp legends",
    "Playful modular wooden & vivid ABS-plastic modern industrial toy craft",
    "Sharp faceted low-poly crystal & matte carbon-fiber 3D tokens",
    "Clean flat editorial vector illustration with bold uniform 2.5px black ink contours",
    "Translucent frosted glass tiles paired with solid hyper-saturated 3D geometric pins",
    "Glossy enamel-pin 3D badges with raised dark-chrome metal walls and vivid color fills",
    "Modular magnetic board tiles, sliders & physical toggle tokens photographed straight-on",
    "Dynamic ribbons of crisp multi-lane vector arrows with floating 3D sphere markers",
    "Contemporary sporting-goods technical mesh, vulcanized rubber & neon Volt accents",
    "Clean botanical 3D stylized low-gloss sculptures on stark minimal geometry",
    "Bold chromatic halftone dots in electric cyan/magenta over crisp pure-white studio ground",
    "Precision watchmaking / camera-optics anodized rings & sapphire-glass tokens",
    "Chunky interlocking 3D puzzle & staircase blocks in vivid primary pigments",
    "Crisp architectural maquette in pure white museum board and one fluorescent acrylic accent",
    "Playful contemporary mascot character in matte 3D vinyl interacting with flat SVG UI cards",
    "High-gloss automotive lacquer 3D forms paired with ultra-flat Swiss vector diagrams",
    "Clean dark-carbon instrument vector stage with glowing emerald and tangerine node tokens",
    "Contemporary festival badge & lanyard-tag modular graphic system with 3D charm icons",
]

CONTEMPORARY_STUDIOS: list[str] = [
    "Koto Studio bold contemporary brand pop (oversized friendly geometry & electric saturation)",
    "Collins festival-winning brand architecture (fearless scale contrast & vivid color-blocking)",
    "Teenage Engineering neo-industrial pop (clean light-grey/white field, technical ticks & bright orange focus)",
    "Studio Dumbar kinetic Swiss motion poster grammar (stark grid broken by bold dynamic 3D/vector motion)",
    "Spotify Wrapped high-energy chromatic card grammar (vibrant duotone blocks & kinetic vector paths)",
    "Apple Bento keynote stage clarity (crisp rounded modular cells, generous air & one hero object per cell)",
    "Nothing OS neo-industrial precision (cool stone/carbon ground, dot-matrix accents & stark monochrome + 1 red signal)",
    "Linear / Stripe razor-sharp technical diagram elegance (hairline vector tracks, subtle elevation & crisp focus)",
    "Pentagram contemporary environmental supergraphics (monumental directional arrows & architectural proportion)",
    "Gentle Monster / A24 contemporary sculptural gallery minimalism (dramatic negative space & one surreal 3D object)",
    "MSCHF / Nike Lab drop-culture audacity (die-cut sticker callouts, bold caution-yellow accents & raw energy)",
    "Duolingo / Kurzgesagt-2026 vibrant explainer stage (clean flat geometric tracks + expressive 3D/vector actors)",
    "Readymag / Godly experimental contemporary digital editorial (asymmetric scale & kinetic focal tension)",
    "Kurppa Hosk Nordic contemporary modernist clarity (pure optical ground, stark black ink & one electric hue)",
    "Dropbox Brand Studio playful contrast (clean editorial grid + bold expressive geometric/3D spot art)",
    "Figma Config festival visual system (playful geometric connectors, cursor tags & vivid multi-accent joy)",
    " Braun-2026 Dieter Rams neo-functionalist light-mode product grid (quiet neutral field + 1 functional orange control)",
    "Contemporary Tokyo design-museum poster clarity (razor-sharp white space, micro-indices & vivid geometric emblem)",
    "Cannes Lions Design Grand Prix contemporary campaign board (one unforgettable visual metaphor + crisp proof numbers)",
    "Modern architectural competition diagram board (clean isometric stages, crisp routing arrows & bold accent callouts)",
    "Contemporary fintech flagship product launch aesthetic (titanium-light surfaces, crisp tabular metrics & cobalt accent)",
    "Independent modern art-book publishing minimalism (pure white margin discipline + vivid full-saturation object plate)",
    "Contemporary kinetic sports-broadcast graphics (razor-sharp angled speed blocks, Volt lime & instant metric legibility)",
    "Modern interactive science-center exhibit graphics (tactile physical tokens over clean bold vector flowcharts)",
    "Contemporary audio-synth & modular plugin visual design (clean patch-cable vector routing & vivid knob tokens)",
    " Zurich 2026 neo-grotesque poster modernism (mathematical asymmetric grid + hyper-saturated contemporary color)",
    "Contemporary Korean brand-experience studio pop (clean pastel-meets-electric contrast & playful 3D collectible mascots)",
    "Modern mobility & EV HMI clean telemetry aesthetic (crisp vector lane geometry on bright daylight or deep slate)",
    "Contemporary creative-coding & generative-design festival identity (algorithmic geometric rhythm & crisp vector rules)",
    "Flagship developer-conference keynote visual system (clean modular stage, zero clutter & bold animated state diagrams)",
    "Contemporary packaging-led DTC challenger brand pop (punchy color blocks, bold badges & tactile 3D product hero)",
    "Modern museum wayfinding & pictogram system (2px crisp geometric icons, numbered pills & unmistakable hierarchy)",
]

CONTEMPORARY_PALETTES: list[dict[str, str]] = [
    {
        "name": "Optical Studio White, Stark Carbon & Signal Orange + Electric Cobalt",
        "ground": "#F6F7F9", "surface": "#EAECEF", "ink": "#111318", "muted": "#58606E", "accent": "#B83200", "aux": "#0047FF",
    },
    {
        "name": "Pure Gallery White, Carbon Black & International Klein Blue + Vivid Coral",
        "ground": "#FFFFFF", "surface": "#F1F4F9", "ink": "#0F1115", "muted": "#5A606D", "accent": "#0038FF", "aux": "#E0241A",
    },
    {
        "name": "Titanium Silver, Stark Ink & Electric Ultramarine + Acid Lime Highlights",
        "ground": "#EEF1F6", "surface": "#E1E6EF", "ink": "#101217", "muted": "#525A68", "accent": "#1633FF", "aux": "#127A3A",
    },
    {
        "name": "Deep Obsidian Carbon, Crisp White & Electric Emerald + Tangerine",
        "ground": "#0A0D14", "surface": "#141926", "ink": "#F7F9FC", "muted": "#94A0B8", "accent": "#00E599", "aux": "#FF6B2C",
    },
    {
        "name": "Cool Stone Light, Matte Graphite & LED Red-Orange Signal",
        "ground": "#F2F4F7", "surface": "#E4E8EE", "ink": "#121417", "muted": "#575E68", "accent": "#D12600", "aux": "#0055FF",
    },
    {
        "name": "Deep Midnight Navy-Black, Ice White & Acid Volt Lime + Cyan",
        "ground": "#0C101D", "surface": "#161D31", "ink": "#F8FAFC", "muted": "#98A4C0", "accent": "#C6FF00", "aux": "#38BDF8",
    },
    {
        "name": "Crisp Ice Blue-White, Deep Navy Ink & Hot Magenta-Rose",
        "ground": "#F4F7FB", "surface": "#E5ECF5", "ink": "#0D1829", "muted": "#4E5F78", "accent": "#C81058", "aux": "#0051FF",
    },
    {
        "name": "Carbon Slate, Pure White & Sunny Cyber Yellow + Electric Sky",
        "ground": "#111318", "surface": "#1C2029", "ink": "#F8F9FB", "muted": "#9CA3B0", "accent": "#FFD600", "aux": "#38BDF8",
    },
    {
        "name": "Soft Mint-White Studio, Deep Forest-Black & Electric Cobalt",
        "ground": "#F1F7F4", "surface": "#E1EDE7", "ink": "#0E1A14", "muted": "#4B6156", "accent": "#003CE0", "aux": "#C92A2A",
    },
    {
        "name": "Rich Cobalt Night, Pure White & Acid Lime + Warm Amber",
        "ground": "#0B1938", "surface": "#132752", "ink": "#FFFFFF", "muted": "#A3B8E0", "accent": "#C6FF00", "aux": "#FFB020",
    },
    {
        "name": "Crisp Alabaster, Jet Black & Electric Violet-Indigo + Teal",
        "ground": "#F8F8FA", "surface": "#ECECF2", "ink": "#121217", "muted": "#5B5B6B", "accent": "#4F26E8", "aux": "#097A7A",
    },
    {
        "name": "Dark Espresso-Carbon, Crisp White & Luminous Coral-Orange + Mint",
        "ground": "#141115", "surface": "#221D24", "ink": "#FAF8FB", "muted": "#ABA2B0", "accent": "#FF7A45", "aux": "#2EE59D",
    },
]

FRAME_GEOMETRIES: list[str] = [
    "Clean modular Bento stage (2-4 crisp CSS cells with isolated floating 3D/cutout actors)",
    "Dynamic 25-degree diagonal vector track with isolated cutout tokens sliding along nodes",
    "Asymmetric giant focal actor on 60% clean open studio ground with crisp SVG leader callouts",
    "Concentric orbital SVG rings radiating from one central cutout emblem",
    "Left-to-right 3-stage procedural pipeline spine connected by animated SVG arrows",
    "Split high-contrast comparison stage (muted baseline vs. vivid accented proof)",
    "Isometric 30-degree modular layer stack separating cleanly along vertical GPU transforms",
    "Open Swiss hairline coordinate grid with die-cut sticker actors snapping onto intersections",
    "Three-plane parallax stage (crisp foreground badges, midground hero actor, clean geometric backdrop)",
    "Monumental metric centerpiece flanked by compact tactile 3D proof tokens",
    "Stepped kinetic staircase of flat CSS color blocks with a floating 3D object bridging steps",
    "Overhead modular workbench layout (knolling) where each tool/token animates independently",
]

# ---------------------------------------------------------------------------
# OPTIONAL --vintage POOLS (Historical Fine Art + CARI 1950s-1990s + Print)
# ---------------------------------------------------------------------------

VINTAGE_ART: list[str] = [
    "Japanese Ukiyo-e woodblock printmaking (Hokusai / Hiroshige)",
    "1920s Dadaist photomontage & cut-paper collage",
    "Art Nouveau botanical arabesque (Alphonse Mucha)",
    "Russian Suprematism (Kazimir Malevich geometric tension)",
    "16th-century Persian miniature illumination",
    "Byzantine gold-tessera mineral mosaic",
    "17th-century Flemish botanical copperplate etching",
    "Henri Matisse Fauvist gouache paper cut-outs",
    "Mexican folk muralism & carved linocut",
    "Weimar Bauhaus constructive geometry",
    "French Art Deco geometric travel poster (A.M. Cassandre)",
    "Polish School of Posters metaphorical gouache",
    "Viennese Secession gold-leaf geometric ornament",
    "Czech Cubist angular poster graphics",
]

VINTAGE_CARI: list[str] = [
    "Utopian Scholastic (1990s museum encyclopedia wonder)",
    "Cassette Futurism (late-1970s analog space telemetry)",
    "Global Village Coffeehouse (1990s earthy woodcut sun & terracotta)",
    "Paperback Chic (1960s Penguin/Pelican book-cover restraint)",
    "Whimsigothic (1990s celestial sun-and-moon velvet alchemy)",
    "Airbrush Surrealism (1970s analog chrome & desert horizon)",
    "Mid-Century Atomic Modern (1950s playful organic forms)",
    "Diner Kitsch (1950s enamel badge & checkerboard nostalgia)",
    "Memphis-Milano (1980s Ettore Sottsass terrazzo & bold laminates)",
    "Radical Surrealism (1970s painted sci-fi album art)",
]

VINTAGE_SCHOOLS: list[str] = [
    "Cuban OSPAAAL flat silkscreen poster art",
    "Japanese vintage apothecary & matchbox compartmented packaging",
    "19th-century naturalist cabinet-of-curiosities specimen atlas plate",
    "Vintage 1970s airline luggage-tag & perforated ticket system",
    "Blue Note Records dramatic two-tone sleeve composition",
    "1970s popular-science journal & filmstrip diagram art",
    "Botanical herbarium archival specimen mount sheet",
    "Letterpress woodblock broadside showbill",
]


def _rel_lum(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    rgb = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(c1: str, c2: str) -> float:
    l1, l2 = _rel_lum(c1), _rel_lum(c2)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)


def verify_palettes() -> None:
    for p in CONTEMPORARY_PALETTES:
        c_ink = contrast_ratio(p["ground"], p["ink"])
        c_mut = contrast_ratio(p["ground"], p["muted"])
        c_acc = contrast_ratio(p["ground"], p["accent"])
        if c_ink < 7.0 or c_mut < 4.5 or c_acc < 4.5:
            raise ValueError(
                f"Palette '{p['name']}' failed WCAG gate: ink={c_ink:.2f}, muted={c_mut:.2f}, accent={c_acc:.2f}"
            )


def make_entropy_key(length: int = 100) -> str:
    return "".join(RNG.choice(ALPHANUM) for _ in range(length))


def load_custom_styles(path: Path) -> list[str]:
    raw = path.read_text(encoding="utf-8").strip()
    if raw.startswith("["):
        items = [str(x).strip() for x in json.loads(raw) if str(x).strip()]
    else:
        items = [
            line.strip().lstrip("-*0123456789.) ").strip()
            for line in raw.splitlines()
            if line.strip()
        ]
    if len(items) < 3:
        raise ValueError(f"Custom style file {path} must contain at least 3 styles (found {len(items)}).")
    return items


def roll_once(mode: str, custom_pool: list[str] | None = None) -> dict[str, Any]:
    entropy = make_entropy_key(100)

    if mode == "from-file" and custom_pool:
        picks = RNG.sample(custom_pool, 3)
        return {
            "mode": "from-file (3 cryptographic draws from custom pool)",
            "entropy_key": entropy,
            "axes": {
                "style_1": picks[0],
                "style_2": picks[1],
                "style_3": picks[2],
            },
            "master_image_prompt_scaffold": (
                f"Create a pure contemporary visual concept artwork (zero text, zero UI chrome, zero watermarks, "
                f"zero aged vintage paper) synthesizing one unified visual language from: "
                f"(1) {picks[0]}, (2) {picks[1]}, and (3) {picks[2]}."
            ),
        }

    if mode == "vintage":
        art = RNG.choice(VINTAGE_ART)
        cari = RNG.choice(VINTAGE_CARI)
        school = RNG.choice(VINTAGE_SCHOOLS)
        return {
            "mode": "vintage (Historical Fine Art x CARI Era x Classic Print School)",
            "entropy_key": entropy,
            "axes": {
                "axis_1_historical_art": art,
                "axis_2_cari_era": cari,
                "axis_3_classic_print_school": school,
            },
            "master_image_prompt_scaffold": (
                f"Create an expressive pure visual concept illustration (zero text, zero letters, zero watermarks) "
                f"fusing three historical visual worlds: (1) {art}, (2) {cari}, and (3) {school}."
            ),
        }

    if mode == "flat":
        pal_names = [f"{p['name']} ({p['ground']} / {p['ink']} / {p['accent']})" for p in CONTEMPORARY_PALETTES]
        unified = CONTEMPORARY_MEDIA + CONTEMPORARY_STUDIOS + pal_names
        picks = RNG.sample(unified, 3)
        return {
            "mode": "flat-contemporary (3 random draws from 80-item Contemporary 2026 catalog)",
            "entropy_key": entropy,
            "axes": {
                "contemporary_pole_1": picks[0],
                "contemporary_pole_2": picks[1],
                "contemporary_pole_3": picks[2],
            },
            "master_image_prompt_scaffold": (
                f"Create a crisp, vibrant 2026 contemporary visual concept artwork (zero text, zero vintage sepia) "
                f"fusing: (1) {picks[0]}, (2) {picks[1]}, and (3) {picks[2]}."
            ),
        }

    if mode == "deep":
        m1 = RNG.choice(CONTEMPORARY_MEDIA)
        s2 = RNG.choice(CONTEMPORARY_STUDIOS)
        m3 = RNG.choice([x for x in CONTEMPORARY_MEDIA if x != m1])
        geom = RNG.choice(FRAME_GEOMETRIES)
        pal = RNG.choice(CONTEMPORARY_PALETTES)
        c_ink = round(contrast_ratio(pal["ground"], pal["ink"]), 1)
        c_acc = round(contrast_ratio(pal["ground"], pal["accent"]), 1)
        return {
            "mode": "deep-contemporary (5 pure 2026 visual axes, motion-hybrid ready, zero typography axis)",
            "entropy_key": entropy,
            "axes": {
                "axis_1_primary_craft_medium": m1,
                "axis_2_contemporary_studio_grammar": s2,
                "axis_3_secondary_material_contrast": m3,
                "axis_4_motion_ready_frame_geometry": geom,
                "axis_5_chromatic_palette": (
                    f"{pal['name']} — ground {pal['ground']}, surface {pal['surface']}, "
                    f"ink {pal['ink']} ({c_ink}:1), muted {pal['muted']}, accent {pal['accent']} ({c_acc}:1)"
                ),
            },
            "css_tokens": pal,
            "master_image_prompt_scaffold": (
                f"Create a vibrant 2026 contemporary pure visual concept artwork (zero text, zero watermarks, "
                f"zero vintage yellowing) fusing (1) {m1} with (2) {s2} and (3) {m3}; structured along (4) {geom}; "
                f"strictly color-locked to (5) ground {pal['ground']}, ink {pal['ink']}, muted {pal['muted']}, "
                f"and focal accent {pal['accent']}."
            ),
            "carrier_comp_prompt_scaffold": (
                "Using the generated Master Style Image as strict visual reference, design an edge-to-edge "
                "motion-ready layout comp image where the background stage uses clean flat CSS/SVG blocks and "
                "all 3D/illustrated subjects are self-contained closed-silhouette actors easy to animate as RGBA cutouts."
            ),
        }

    # Default: 3 Contemporary 2026 Visual Axes (0% retro!)
    medium = RNG.choice(CONTEMPORARY_MEDIA)
    studio = RNG.choice(CONTEMPORARY_STUDIOS)
    pal = RNG.choice(CONTEMPORARY_PALETTES)
    c_ink = round(contrast_ratio(pal["ground"], pal["ink"]), 1)
    c_acc = round(contrast_ratio(pal["ground"], pal["accent"]), 1)
    return {
        "mode": "contemporary-3-axis (2026 Craft Medium x Studio Grammar x Chromatic Energy — 0% retro)",
        "entropy_key": entropy,
        "axes": {
            "axis_1_contemporary_medium": medium,
            "axis_2_studio_grammar": studio,
            "axis_3_chromatic_energy": (
                f"{pal['name']} (ground {pal['ground']}, ink {pal['ink']} [{c_ink}:1], accent {pal['accent']} [{c_acc}:1])"
            ),
        },
        "css_tokens": pal,
        "master_image_prompt_scaffold": (
            f"Create a crisp, vibrant 2026 contemporary visual concept artwork (zero text, zero letters, "
            f"zero vintage/aged-paper patina) fusing three contemporary poles: "
            f"(1) {medium}, (2) {studio}, and (3) {pal['name']} "
            f"(ground {pal['ground']}, ink {pal['ink']}, accent {pal['accent']}, secondary {pal['aux']})."
        ),
        "carrier_comp_prompt_scaffold": (
            "Using the generated Master Style Image as strict visual reference, design an edge-to-edge "
            "motion-ready layout comp image of [TARGET SLIDE / WEBSITE HERO / SCROLL CHAPTER / POSTER]: "
            "keep background geometry flat and CSS/SVG-friendly, and keep raster objects as self-contained "
            "closed-silhouette actors so they can bounce, rotate, scale, and slide cleanly as RGBA cutouts."
        ),
    }


def format_human(rolls: list[dict[str, Any]]) -> str:
    lines: list[str] = []
    for idx, r in enumerate(rolls, 1):
        lines.append(f"=== STYLE ROULETTE ROLL #{idx} [{r['mode']}] ===")
        lines.append(f"Entropy Key (100 chars): {r['entropy_key']}")
        lines.append("")
        for k, v in r["axes"].items():
            lines.append(f"  - {k.replace('_', ' ').upper()}: {v}")
        if "css_tokens" in r:
            t = r["css_tokens"]
            lines.append("")
            lines.append(
                f"  CSS :root Lock -> --ground: {t['ground']}; --surface: {t['surface']}; "
                f"--ink: {t['ink']}; --muted: {t['muted']}; --accent: {t['accent']}; --accent-alt: {t['aux']};"
            )
        lines.append("")
        lines.append("  Step 1 (Master Style Image Prompt — 0% text):")
        lines.append(f"    {r['master_image_prompt_scaffold']}")
        if "carrier_comp_prompt_scaffold" in r:
            lines.append("  Step 2 (Motion-Ready Carrier Comp Image -> then HTML/SVG/GSAP code):")
            lines.append(f"    {r['carrier_comp_prompt_scaffold']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    verify_palettes()
    parser = argparse.ArgumentParser(
        description="Cryptographic Style Roulette (100% Contemporary 2026 default; --vintage for historical eras)."
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--deep",
        action="store_true",
        help="Roll 5 pure contemporary visual axes including motion-ready geometry and WCAG hex tokens.",
    )
    group.add_argument(
        "--flat",
        action="store_true",
        help="Roll 3 random poles from the unified Contemporary 2026 catalog.",
    )
    group.add_argument(
        "--vintage",
        action="store_true",
        help="Opt into historical Fine Art x CARI (1950s-1990s) x Classic Print Schools.",
    )
    group.add_argument(
        "--from-file",
        type=Path,
        metavar="PATH",
        help="Roll 3 cryptographic picks from a custom JSON array or newline-delimited style file.",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="Number of independent candidate rolls to generate (default: 1).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON.",
    )
    args = parser.parse_args()

    if args.count < 1 or args.count > 20:
        print("ERROR: --count must be between 1 and 20.", file=sys.stderr)
        return 2

    custom_pool: list[str] | None = None
    mode = "3-axis"
    if args.deep:
        mode = "deep"
    elif args.flat:
        mode = "flat"
    elif args.vintage:
        mode = "vintage"
    elif args.from_file:
        if not args.from_file.is_file():
            print(f"ERROR: File not found: {args.from_file}", file=sys.stderr)
            return 2
        try:
            custom_pool = load_custom_styles(args.from_file)
        except Exception as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2
        mode = "from-file"

    rolls = [roll_once(mode, custom_pool) for _ in range(args.count)]
    if args.json:
        print(json.dumps(rolls if args.count > 1 else rolls[0], indent=2, ensure_ascii=False))
    else:
        sys.stdout.write(format_human(rolls))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
