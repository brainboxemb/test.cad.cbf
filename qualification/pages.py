"""Render published Markdown reports as a small static website without running CAD."""

import argparse
import html
import os
import re
import shutil
from pathlib import Path

import markdown


STYLE = """
body{font:16px/1.5 system-ui,sans-serif;max-width:1100px;margin:2rem auto;padding:0 1rem;color:#24292f}
a{color:#0969da} nav{margin-bottom:1.5rem} table{border-collapse:collapse;width:100%;margin:1rem 0}
td,th{border-bottom:1px solid #d0d7de;text-align:left;padding:.45rem;vertical-align:top}
pre{overflow:auto;background:#f6f8fa;padding:1rem;border-radius:4px} code{font-family:monospace}
img{max-width:100%;height:auto} h2{margin-top:2rem}
"""


def links(text: str) -> str:
    """Replace relative Markdown links with their rendered HTML counterparts."""
    return re.sub(r'href="(?![a-zA-Z][a-zA-Z0-9+.-]*:|//)([^"#?]+)\.md(?=[#"])',
                  r'href="\1.html', text)


def render(source: Path, destination: Path) -> None:
    """Copy the published report and convert its Markdown pages, keeping evidence files."""
    if not (source / "snapshot.json").is_file() or not (source / "index.html").is_file():
        raise ValueError("The published report is incomplete")
    shutil.copytree(source, destination, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".git"))
    (destination / ".nojekyll").touch()
    # Keep the existing detailed HTML case table. The compact README is the home page.
    detailed = destination / "index.html"
    detailed.rename(destination / "cases.html")
    cases = destination / "cases.html"
    cases.write_text(links(cases.read_text(encoding="utf-8")), encoding="utf-8")
    for path in destination.rglob("*.md"):
        home = path == destination / "README.md"
        target = destination / "index.html" if home else path.with_suffix(".html")
        content = path.read_text(encoding="utf-8")
        if home:
            content = content.replace("[HTML results](index.html)", "[All cases](cases.html)")
        body = links(markdown.markdown(content, extensions=["tables", "fenced_code"]))
        root = Path(os.path.relpath(destination, target.parent)).as_posix()
        nav = f'<nav><a href="{root}/index.html">Overview</a> · <a href="{root}/cases.html">All cases</a></nav>'
        title = next((line[2:] for line in content.splitlines() if line.startswith("# ")), "CBF results")
        target.write_text(
            '<!doctype html><html lang="en"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{html.escape(title)}</title><style>{STYLE}</style>{nav}<main>{body}</main></html>',
            encoding="utf-8",
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    render(args.source, args.destination)
