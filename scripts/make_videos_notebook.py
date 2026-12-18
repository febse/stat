"""Collect all videos used in the notebooks listed in _quarto.yml and write
them to a single notebook (also listed in _quarto.yml).

Videos are found as ``{{< video path >}}`` and ``{{< cfvideo id >}}`` shortcodes
in markdown cells.
Each video is listed under the heading of the notebook it comes from, together
with its own title (or the nearest preceding section heading) and a link to the source notebook.
"""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = "99-Videos.ipynb"

VIDEO = re.compile(r"\{\{<\s*(video|cfvideo)\s+(\S+?)(?:\s[^>]*)?>\}\}")
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
VIDEO_TITLE = re.compile(r"\{\.video\b[^}]*?title=\"([^\"]+)\"")
# Review markers: "(YYY) *old* **new**" or "(YYY) **new**"; only the new text is kept.
REVIEW_MARK = re.compile(r"\(YYY\)\s*(?:\*(?!\*)[^*]+\*\s*)?\*\*(.+?)\*\*")
DIV_OPENING = re.compile(r"^:{3,}\s*[^\s:]")
EXPLICIT_ID = re.compile(r"\s*\{[^}]*?#([\w:.-]+)[^}]*\}\s*$")


def slugify(text):
    """Approximate pandoc's auto-identifier for a heading."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[^\w\s.-]", "", text.lower()).strip()
    text = re.sub(r"\s+", "-", text)
    text = re.sub(r"^[^a-z]+", "", text)
    return text or "section"


def chapter_notebooks():
    config = yaml.safe_load((ROOT / "_quarto.yml").read_text(encoding="utf-8"))

    def flatten(entries):
        """List the files in reading order, including those inside parts."""
        for entry in entries:
            if isinstance(entry, dict):
                yield from flatten(entry.get("chapters", []))
            else:
                yield entry

    book = config["book"]
    chapters = flatten(book["chapters"] + book.get("appendices", []))
    return [c for c in chapters if c.endswith(".ipynb") and c != OUTPUT]


def find_videos(path):
    """Return (title, heading, anchor, shortcode, video) tuples in document order.

    The title is the one of the surrounding ``.video`` box or, without it, the heading.
    """
    nb = json.loads((ROOT / path).read_text(encoding="utf-8"))
    found = []
    heading = anchor = None
    seen = {}
    for cell in nb.get("cells", []):
        if cell.get("cell_type") != "markdown":
            continue
        source = cell["source"]
        text = source if isinstance(source, str) else "".join(source)
        # Join shortcodes that are written over several lines.
        text = re.sub(r"\{\{<.*?>\}\}", lambda m: " ".join(m.group(0).split()), text, flags=re.S)
        previous = ""
        box_title = None
        for line in text.splitlines():
            match = HEADING.match(line)
            # A heading right after an opening ":::{...}" line is a callout title, not a section.
            if match and not DIV_OPENING.match(previous):
                heading = REVIEW_MARK.sub(r"\1", match.group(2))
                explicit = EXPLICIT_ID.search(heading)
                if explicit:
                    anchor = explicit.group(1)
                    heading = heading[: explicit.start()]
                else:
                    anchor = slugify(heading)
                    count = seen.get(anchor, 0)
                    seen[anchor] = count + 1
                    if count:
                        anchor = f"{anchor}-{count}"
            box = VIDEO_TITLE.search(line)
            if box:
                box_title = re.sub(r"^Video:\s*|\s*\(click to expand\)$", "", box.group(1))
                box_title = box_title.replace("(optional, click to expand)", "(optional)")
                box_title = box_title[:1].upper() + box_title[1:]
            for shortcode, video in VIDEO.findall(line):
                found.append((box_title or heading, heading, anchor, shortcode, video))
                box_title = None
            if line.strip():
                previous = line.strip()
    return found


def text_cell(cell_type, text):
    lines = text.split("\n")
    source = [line + "\n" for line in lines[:-1]] + [lines[-1]]
    return {"cell_type": cell_type, "metadata": {}, "source": source}


def markdown_cell(text):
    return text_cell("markdown", text)


def raw_cell(text):
    return text_cell("raw", text)


def build_notebook(videos_by_notebook):
    # Quarto drops the attributes of a notebook's first heading, so the title is front matter.
    # It reads attributes in a title only if the title starts with "#".
    cells = [
        raw_cell('---\ntitle: "# Videos {.unnumbered}"\n---'),
        markdown_cell("All videos used in the notebooks, collected in one place."),
    ]
    for path, videos in videos_by_notebook.items():
        if not videos:
            continue
        cells.append(markdown_cell(f"## {Path(path).stem}"))
        for name, heading, anchor, shortcode, video in videos:
            title = f"### {name}\n\n" if name else ""
            target = f"{path}#{anchor}" if anchor else path
            label = f"{Path(path).stem}, section \"{heading}\"" if heading else Path(path).stem
            link = f"\n\n[Go to this video in the chapter: {label}]({target})"
            cells.append(markdown_cell(f"{title}{{{{< {shortcode} {video} >}}}}{link}"))
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def update_quarto_config():
    """Add the notebook to the chapters, before the references page."""
    path = ROOT / "_quarto.yml"
    text = path.read_text(encoding="utf-8")
    if re.search(rf"^\s*-\s*{re.escape(OUTPUT)}\s*$", text, re.M):
        return False
    references = re.search(r"^(\s*)-\s*references\.qmd\s*$", text, re.M)
    if references:
        entry = f"{references.group(1)}- {OUTPUT}\n"
        text = text[: references.start()] + entry + text[references.start():]
    else:
        last = list(re.finditer(r"^(\s*)-\s*\S+\.(?:ipynb|qmd)\s*$", text, re.M))[-1]
        text = text[: last.end()] + f"\n{last.group(1)}- {OUTPUT}" + text[last.end():]
    path.write_text(text, encoding="utf-8")
    return True


def main():
    videos = {path: find_videos(path) for path in chapter_notebooks()}
    result = json.dumps(build_notebook(videos), indent=1, ensure_ascii=False) + "\n"
    target = ROOT / OUTPUT
    if not target.exists() or target.read_text(encoding="utf-8") != result:
        target.write_text(result, encoding="utf-8")
    update_quarto_config()


if __name__ == "__main__":
    main()
