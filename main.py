#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the single-line entry deterministically to entry.txt.

Stdlib only. The output directory defaults to /output and can be
overridden with the OUTPUT_DIR environment variable.
"""
import os
from pathlib import Path

# Final wording: a peacekeeping robot settling Christmas-morning
# mince-pie custody, leaving only crumbs and regret. Under 160.
ENTRY = (
    "The peacekeeping robot settled Christmas-morning mince-pie "
    "custody fairly; both sides got crumbs and instant regret."
)
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    target.write_text(ENTRY + "\n", encoding="utf-8")
    target.chmod(OUTPUT_MODE)


if __name__ == "__main__":
    main()
