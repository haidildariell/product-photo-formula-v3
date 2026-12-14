#!/usr/bin/env python3
"""The Product Photo Prompt Formula - make.fun entry.

Emits the single formula entry text to the grader output directory.
Stdlib only, deterministic, output-first.
"""

import os
import stat
import sys

ENTRY = (
    'Swap only [PRODUCT] and [FINISH]: "Studio e-commerce photo of [PRODUCT], '
    '[FINISH], centred on a matte warm-white sweep, filling 70% of frame '
    'height, front label readable, lettering exact. Lighting: 5000K diffused '
    'key upper-left, white bounce fill at half strength, one soft shadow '
    'lower-right. Angle: eye-level, turned 30 degrees left. Lens: 100mm '
    'macro, f/8, sharp front to back. Style: clean catalogue, true colour, '
    'square crop. Finish: transparent=backlit edge glow; matte=soft wrap; '
    'metallic=one strip reflection. No hands, props, duplicates, warped '
    'text, watermark."\n'
    'EXAMPLE: 40mm brushed-brass padlock, metallic: shackle closed, keyhole '
    'and engraved 40 sharp, one strip reflection down its left edge, soft '
    'shadow lower-right.'
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_best_effort(path, data):
    """Write data to path and set 0644; swallow OSError (read-only grader)."""
    try:
        with open(path, "wb") as fh:
            fh.write(data)
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        return True
    except OSError:
        return False


def main():
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    data = (ENTRY + "\n").encode("utf-8")
    out = output_dir()
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        pass
    write_best_effort(os.path.join(out, "entry.txt"), data)
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    write_best_effort(local, data)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
