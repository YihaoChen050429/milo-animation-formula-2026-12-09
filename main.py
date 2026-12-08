#!/usr/bin/env python3
"""Milo Animation Formula entry generator.

Writes a scene-locked animation formula to output/entry.txt
locally and to /output/entry.txt in the make.fun sandbox.
"""

import os
import sys


def milo_formula():
    """Return the formula text, under 1000 characters.

    Lock the cat first, then change only the scene:
    same face, same collar, same lantern, every time.
    """
    lock = 'Lock Milo: "Milo, small orange tabby cat, round face,'
    lock += ' green eyes, tiny red collar, paper lantern in paw."'
    lock += " Copy this block word-for-word in every scene;"
    lock += " change only action, camera, background."
    negative = " Negative: no breed change, no eye change,"
    negative += " no collar change, no extra cats."
    workflow = " Workflow: 1 reference image + 1 seed,"
    workflow += " same 1280x720, 24fps."
    scenes = " Scenes: (1) alley, rain, lantern glow;"
    scenes += " (2) rooftop jump, slow motion;"
    scenes += " (3) home window, warm light, sleep."
    sound = " Sound: same soft rain + one gentle piano line."
    motion = " Motion: micro-motion only - blink, ear twitch,"
    motion += " tail sway."
    check = " Check after render: same face, same collar,"
    check += " same lantern in every scene."
    return lock + negative + workflow + scenes + sound + motion + check


def main():
    text = milo_formula().strip()
    if not text or len(text) > 1000:
        print("bad entry length", file=sys.stderr)
        return 1
    for path in ("output/entry.txt", "/output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError:
            continue
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
