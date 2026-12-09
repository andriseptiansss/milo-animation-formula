"""Scene-Locked: The Milo Animation Formula — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a production-ready formula for AI animation video of Milo the Orange
Cat and the Rain Lantern — a prompt template, a workflow, a tool chain
with settings, and the scene-by-scene application to that story.
"""
import os
from pathlib import Path

TEXT = """MILO SCENE-LOCK FORMULA
CHARACTER LOCK (paste into every prompt): "Milo, small orange tabby kitten, big round green eyes, pink nose, fluffy tail, blue knitted scarf — same face, fur and scarf in every shot." Ref: one character sheet + seed 42 + previous scene's last frame.
PROMPT TEMPLATE: [3D Pixar style, 9:16, 24fps] + CHARACTER LOCK + [one action, one verb] + [camera: slow dolly-in, eye level] + [light: rain-blue night, lantern gold 3200K] + [sound: rain -18dB, piano 60bpm, lantern hum 220Hz, one narrator].
WORKFLOW: 1. Lock sheet, seed 42. 2. One scene at a time; last frame starts the next. 3. Check frame 1 vs sheet; regenerate on drift. 4. Mix -14 LUFS; rain bed never stops.
SCENES: 1. Rainy street: Milo finds the dark lantern. 2. It ignites; gold on wet cobbles. 3. Milo carries it home; glow shared with friends.
TOOLS: image model (sheet), image-to-video per scene, locked voice, ffmpeg loudnorm.
QA: same eyes, scarf, hum, gold every scene — if one breaks, redo that scene only."""

MAX_CHARS = 1000


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    if "Milo" not in TEXT or "seed 42" not in TEXT:
        raise SystemExit("formula must lock the character")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
