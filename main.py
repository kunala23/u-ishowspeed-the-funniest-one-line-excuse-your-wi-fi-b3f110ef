#!/usr/bin/env python3
"""Write one funny line: the Wi-Fi router's excuse for dropping.

The joke is built from concrete router life -- a microwave shouting on
2.4 GHz, a queue of devices, and the dreaded amber light -- and lands
on the twist that the drop was not a failure but a staged exit.
"""

import os

# One line, English, in the router's own voice, well under 200 chars.
LINE = (
    "I didn't drop — when the microwave screamed on 2.4GHz and 41 devices "
    "queued behind my amber light, I faked my own death until you "
    "unplugged me back to life."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
