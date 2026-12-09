"""Build a static chapter reader from one Markdown document."""
import argparse
import re
from dataclasses import dataclass, field
from html import escape
from pathlib import Path
from uuid import uuid4
from xml.etree import ElementTree as ET

from markdown import Markdown
from markdown.extensions import Extension
from markdown.extensions.toc import slugify_unicode
from markdown.treeprocessors import Treeprocessor


@dataclass
class Chapter:
    title: str
    filename: str
    sections: list[tuple[str, str]] = field(default_factory=list)

    @property
    def short(self):
        return self.title.partition(" — ")[0]


def unique_slug(title, used):
    base = slugify_unicode(title, "-") or "section"
    slug = base
    suffix = 2
    while slug in used:
        slug = f"{base}-{suffix}"
        suffix += 1
    used.add(slug)
    return slug


class Outline(Treeprocessor):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.chapters = []
        self.marker = "chapter-boundary-" + uuid4().hex

    def run(self, root):
        filenames = {"index"}
        anchors = {"reading"}
        for element in list(root):
            title = "".join(element.itertext()).strip()
            if element.tag == "h1":
                if self.title or self.chapters:
                    raise ValueError("Use one course title before the chapters.")
                self.title = title
                root.remove(element)
            elif element.tag == "h2":
                title = re.sub(r"^\d+\.\s+", "", title)
                filename = unique_slug(title, filenames) + ".html"
                self.chapters.append(Chapter(title, filename))
                element.tag = "p"
                element.clear()
                element.text = self.marker
                anchors = {"reading"}
            elif element.tag in {"h3", "h4", "h5", "h6"} and self.chapters:
                section_id = unique_slug(title, anchors)
                if element.tag == "h3":
                    self.chapters[-1].sections.append((title, section_id))
                element.tag = "h" + str(int(element.tag[1]) - 1)
                element.set("id", section_id)
            elif element.tag == "p":
                if element.findtext("strong") == "Checkpoint.":
                    element.set("class", "checkpoint")
                elif element.findtext("em", "").startswith("Source:"):
                    element.set("class", "source")
            elif element.tag == "table":
                wrapper = ET.Element("div", {"class": "table-scroll", "tabindex": "0"})
                root.insert(list(root).index(element), wrapper)
                root.remove(element)
                wrapper.append(element)


class ReaderExtension(Extension):
    def __init__(self, outline):
        super().__init__()
        self.outline = outline

    def extendMarkdown(self, md):
        # The input is study text. Render literal angle brackets outside code too.
        md.preprocessors.deregister("html_block")
        md.inlinePatterns.deregister("html")
        md.treeprocessors.register(self.outline, "chapter_outline", 5)


def document(title, course, body):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><link rel="stylesheet" href="reader.css"></head>
<body><a class="skip" href="#reading">Skip to reading</a>
<header><a href="index.html"><span aria-hidden="true">▤</span> {escape(course)}</a></header>
{body}</body></html>
"""


def chapter_list(chapters, current=None):
    items = []
    for i, chapter in enumerate(chapters, 1):
        active = ' aria-current="page"' if chapter is current else ""
        items.append(f'<li><a class="chapter" href="{chapter.filename}"{active}>'
                     f'<span class="number">{i:02}</span> {escape(chapter.short)}</a></li>')
    return '<ol class="chapters">' + "".join(items) + '</ol>'


def adjacent(chapter, rel, label):
    return (f'<a rel="{rel}" href="{chapter.filename}"><small>{label}</small>'
            f'{escape(chapter.short)}</a>')


def build(source: Path, output: Path) -> None:
    outline = Outline()
    parser = Markdown(tab_length=2, extensions=["fenced_code", "tables", "sane_lists", ReaderExtension(outline)])
    rendered = parser.convert(source.read_text(encoding="utf-8"))
    intro, *bodies = rendered.split(f"<p>{outline.marker}</p>")
    chapters = outline.chapters
    if not outline.title or not chapters:
        raise ValueError("Provide a # course title and at least one ## chapter.")
    course = outline.title
    first = chapters[0]
    home = f"""<main id="reading" class="home">
<h1>{escape(course)}</h1>{intro}
<a class="start" href="{first.filename}">Start with {escape(first.short)} →</a>
<nav aria-label="Course outline"><h2>Chapters</h2>{chapter_list(chapters)}</nav></main>"""
    files = {"index.html": document(course, course, home)}
    for i, (chapter, article) in enumerate(zip(chapters, bodies, strict=True)):
        contents = chapter_list(chapters, chapter)
        sections = "".join(f'<li><a href="#{slug}">{escape(name)}</a></li>'
                           for name, slug in chapter.sections)
        local = f'<nav class="outline" aria-label="Sections"><b>On this page</b><ul>{sections}</ul></nav>' if sections else ""
        previous = adjacent(chapters[i-1], "prev", "← Previous chapter") if i else ""
        following = adjacent(chapters[i+1], "next", "Next chapter →") if i+1 < len(chapters) else ""
        body = f"""<div class="layout"><aside>
<details open><summary>Contents</summary><nav aria-label="Chapters">{contents}</nav></details>
</aside><main id="reading"><div class="position">Chapter {i+1} of {len(chapters)}</div>
<h1>{escape(chapter.title)}</h1>{local}<article>{article}</article>
<nav class="turn" aria-label="Continue reading">{previous}{following}</nav></main></div>"""
        files[chapter.filename] = document(f"{chapter.short} · {course}", course, body)
    files["reader.css"] = Path(__file__).with_name("reader.css").read_text(encoding="utf-8")
    output.mkdir(parents=True, exist_ok=True)
    marker = output / ".chapter-reader"
    if any(output.iterdir()) and not marker.is_file():
        raise ValueError("Choose an empty output directory or a previous chapter-reader build.")
    old_files = marker.read_text().splitlines() if marker.exists() else []
    for name, content in files.items():
        (output / name).write_text(content, encoding="utf-8")
    for name in set(old_files) - files.keys():
        if Path(name).name == name and name.endswith(".html"):
            (output / name).unlink(missing_ok=True)
    marker.write_text("\n".join(files), encoding="utf-8")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("--output", type=Path, default=Path("_site"))
    args = cli.parse_args()
    build(args.source, args.output)
