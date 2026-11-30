import argparse
import json
from pathlib import Path
from . import render_html, render_svg

def main():
    parser = argparse.ArgumentParser(description="Render portable trace JSON offline")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.input.stat().st_size > 16 * 1024 * 1024:
        parser.error("input exceeds 16 MiB")
    data = json.loads(args.input.read_text(encoding="utf-8"))
    render = {".html": render_html, ".svg": render_svg}.get(args.output.suffix.lower())
    if render is None:
        parser.error("output must end in .html or .svg")
    args.output.write_text(render(data), encoding="utf-8")

if __name__ == "__main__":
    main()
