#!/usr/bin/env python3
"""sitemap.txt generator.

Writes `sitemaps/sitemap.txt`.
"""

import json
from pathlib import Path


ENTITIES = Path("dumps/deckenmalerei.eu/2025_02/entities.json")
OUT = Path("sitemaps/sitemap.txt")
BASE = "https://www.deckenmalerei.eu/"


def main():
    data = json.loads(ENTITIES.read_text(encoding="utf-8"))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    written = 0
    with OUT.open("w", encoding="utf-8") as out:
        for obj in data:
            out.write(BASE + obj["ID"] + "\n")
            written += 1

    print(f"Wrote {written} URLs to {OUT}")


if __name__ == "__main__":
    main()
