#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "Secret: sift fines (bitterness) from 100g coarse sea-salt medium roast; "
    "jar + 800g filtered water (1:8), stir 30s, steep 16h/20C. "
    "Paper-filter, never squeeze. Dilute 1:1 water/ice."
)


def main() -> None:
    # Gate: 1..180 characters. 1:8 concentrate diluted 1:1 lands near 1:16.
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
