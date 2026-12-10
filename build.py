"""Build the static site.

Fills the placeholders in src/*.html with the data files and writes
self-contained pages to the repository root, where GitHub Pages serves them:

    src/portrait.html  -> index.html
    src/landscape.html -> landscape.html

Usage:  python build.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGES = {"portrait.html": "index.html", "landscape.html": "landscape.html"}


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8").strip()


def main() -> None:
    data = read("data/flights.json")
    states = read("data/states-path.txt")
    airports = read("data/airports.json")
    for src, out in PAGES.items():
        html = read(f"src/{src}")
        for key in ("__DATA__", "__STATES__", "__AP__"):
            if key not in html:
                raise SystemExit(f"{src}: placeholder {key} not found")
        html = (html.replace("__DATA__", data)
                    .replace("__STATES__", states)
                    .replace("__AP__", airports))
        (ROOT / out).write_text(html + "\n", encoding="utf-8")
        print(f"built {out} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
