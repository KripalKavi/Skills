#!/usr/bin/env python3
"""Render text-and-table Markdown runbooks to a readable, linked PDF.

Usage: python render_runbook.py INPUT.md OUTPUT.pdf
Requires ReportLab. No remote content is fetched and no Markdown is executed.
Unsupported images, HTML blocks, and diagrams raise an actionable error.
"""
from __future__ import annotations

import argparse
from html import escape
from pathlib import Path, PureWindowsPath
import re
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    HRFlowable, LongTable, Paragraph, SimpleDocTemplate, Spacer, TableStyle,
)


def href(value: str) -> str:
    """Keep URLs, and express explicit absolute local paths as file URIs."""
    if re.match(r"^[A-Za-z]:[\\/]", value):
        return PureWindowsPath(value).as_uri()
    if value.startswith("/"):
        return Path(value).as_uri()
    return value


def inline(text: str) -> str:
    """Render a conservative inline subset without evaluating embedded HTML."""
    pattern = re.compile(
        r"(`[^`]+`|\[[^\]]+\]\([^)]+\)|\*\*[^*]+\*\*|(?<!\*)\*[^*\n]+\*(?!\*))"
    )
    chunks = []
    position = 0
    for match in pattern.finditer(text):
        chunks.append(escape(text[position:match.start()]))
        token = match.group()
        if token.startswith("`"):
            chunks.append(f'<font name="Courier">{escape(token[1:-1])}</font>')
        elif token.startswith("["):
            label, destination = token[1:].split("](", 1)
            destination = href(destination[:-1])
            if re.match(r"^(?:javascript|data):", destination, re.I):
                raise ValueError("Active link schemes are not supported.")
            chunks.append(
                f'<link href="{escape(destination, quote=True)}" color="#125B87">'
                f'{escape(label)}</link>'
            )
        elif token.startswith("**"):
            chunks.append(f"<b>{escape(token[2:-2])}</b>")
        else:
            chunks.append(f"<i>{escape(token[1:-1])}</i>")
        position = match.end()
    chunks.append(escape(text[position:]))
    return "".join(chunks)


def styles():
    base = getSampleStyleSheet()
    result = {
        "body": ParagraphStyle(
            "RunbookBody", fontName="Helvetica", fontSize=10.2, leading=15,
            textColor=colors.HexColor("#243746"), spaceAfter=8,
            splitLongWords=True, allowWidows=0, allowOrphans=0,
        ),
        "prompt": ParagraphStyle(
            "RunbookPrompt", fontName="Courier", fontSize=9, leading=13,
            textColor=colors.HexColor("#20374B"),
            backColor=colors.HexColor("#F0F4F7"), borderPadding=8,
            leftIndent=9, rightIndent=9, spaceBefore=5, spaceAfter=12,
            splitLongWords=True,
        ),
        "quote": ParagraphStyle(
            "RunbookQuote", fontName="Helvetica-Oblique", fontSize=10.2,
            leading=15, leftIndent=14, rightIndent=10,
            textColor=colors.HexColor("#415B70"), spaceAfter=10,
        ),
        "cell": ParagraphStyle(
            "RunbookCell", fontName="Helvetica", fontSize=8.6, leading=12,
            spaceAfter=0, splitLongWords=True,
        ),
        "headercell": ParagraphStyle(
            "RunbookHeaderCell", fontName="Helvetica-Bold", fontSize=8.6,
            leading=12, textColor=colors.white, spaceAfter=0,
        ),
    }
    for level, size in [(1, 21), (2, 15), (3, 11.5), (4, 10.5), (5, 10.2), (6, 10.2)]:
        result[f"h{level}"] = ParagraphStyle(
            f"RunbookHeading{level}", parent=base["Heading2"],
            fontName="Helvetica-Bold", fontSize=size, leading=size * 1.25,
            textColor=colors.HexColor("#183B56"), spaceBefore=14 if level > 1 else 0,
            spaceAfter=8, keepWithNext=True,
        )
    result["list"] = ParagraphStyle(
        "RunbookList", parent=result["body"], leftIndent=17,
        firstLineIndent=-12, spaceAfter=5,
    )
    return result


def table_rows(lines: list[str]):
    return [
        [part.strip().replace(r"\|", "|") for part in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        for line in lines
    ]


def table_separator(line: str) -> bool:
    parts = [part.strip() for part in line.strip().strip("|").split("|")]
    return bool(parts) and all(re.fullmatch(r":?-{3,}:?", part) for part in parts)


def make_table(lines, width, css):
    rows = table_rows([lines[0], *lines[2:]])
    count = len(rows[0])
    if any(len(row) != count for row in rows):
        raise ValueError("A Markdown table has inconsistent column counts.")
    lengths = [
        min(70, max(12, max(len(re.sub(r"\[[^\]]+\]\([^)]+\)", "reference", row[c])) for row in rows)))
        for c in range(count)
    ]
    widths = [width * size / sum(lengths) for size in lengths]
    data = [
        [Paragraph(inline(cell), css["headercell" if r == 0 else "cell"]) for cell in row]
        for r, row in enumerate(rows)
    ]
    result = LongTable(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    result.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#183B56")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F3F6F8")]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, -1), (-1, -1), .5, colors.HexColor("#C7D2DB")),
    ]))
    return result


def flowables(markdown: str, width: float, css):
    lines = markdown.splitlines()
    blocks = []
    i = 0

    def special(line):
        return (
            not line.strip()
            or re.match(r"^\s*(#{1,6}\s|`{3,}|~{3,}|>\s?|\d+[.)]\s|[-*+]\s)", line)
            or re.fullmatch(r"\s*(?:---+|\*\*\*+)\s*", line)
        )

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if re.search(r"!\[[^\]]*\]\(", line) or re.match(r"^\s*<(?:html|div|table|script|svg)\b", line, re.I):
            raise ValueError("Images or HTML blocks require a renderer that preserves those features.")
        fence = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if fence:
            delimiter = fence.group(1)
            if fence.group(2).strip().lower() in {"mermaid", "plantuml"}:
                raise ValueError("Render diagrams separately with an appropriate document renderer.")
            code = []
            i += 1
            while i < len(lines) and not re.fullmatch(r"\s*" + re.escape(delimiter) + r"\s*", lines[i]):
                code.append(lines[i])
                i += 1
            if i == len(lines):
                raise ValueError("Unclosed fenced prompt or code block.")
            for paragraph in "\n".join(code).split("\n\n"):
                blocks.append(Paragraph(escape(paragraph).replace("\n", "<br/>"), css["prompt"]))
            i += 1
            continue
        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        if heading:
            blocks.append(Paragraph(inline(heading.group(2)), css[f"h{len(heading.group(1))}"]))
            i += 1
            continue
        if re.fullmatch(r"\s*(?:---+|\*\*\*+)\s*", line):
            blocks.extend([Spacer(1, 6), HRFlowable(width="100%", color=colors.HexColor("#CFD9E1")), Spacer(1, 6)])
            i += 1
            continue
        if i + 1 < len(lines) and "|" in line and table_separator(lines[i + 1]):
            table = [line, lines[i + 1]]
            i += 2
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                table.append(lines[i])
                i += 1
            blocks.extend([make_table(table, width, css), Spacer(1, 10)])
            continue
        if re.match(r"^\s*>\s?", line):
            quote = []
            while i < len(lines) and re.match(r"^\s*>\s?", lines[i]):
                quote.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            blocks.append(Paragraph(inline(" ".join(quote)), css["quote"]))
            continue
        listed = re.match(r"^\s*(\d+[.)]|[-*+])\s+(.+)$", line)
        if listed:
            prefix = listed.group(1) if listed.group(1)[0].isdigit() else "-"
            blocks.append(Paragraph(escape(prefix) + " " + inline(listed.group(2)), css["list"]))
            i += 1
            continue
        paragraph = [line.strip()]
        i += 1
        while i < len(lines) and not special(lines[i]):
            if i + 1 < len(lines) and "|" in lines[i] and table_separator(lines[i + 1]):
                break
            paragraph.append(lines[i].strip())
            i += 1
        blocks.append(Paragraph(inline(" ".join(paragraph)), css["body"]))
    return blocks


def render(source: Path, destination: Path):
    if source.resolve() == destination.resolve():
        raise ValueError("Input and output must be different files.")
    markdown = source.read_text(encoding="utf-8-sig")
    # Normalize presentation glyphs only; source wording and numbers are retained.
    markdown = markdown.translate(str.maketrans({
        "\u2010": "-", "\u2011": "-", "\u2012": "-", "\u2013": "-", "\u2014": "-",
        "\u2212": "-", "\u2192": "->", "\u2264": "<=", "\u2265": ">=",
    }))
    title_match = re.search(r"^#\s+(.+)$", markdown, re.M)
    title = title_match.group(1) if title_match else source.stem
    destination.parent.mkdir(parents=True, exist_ok=True)
    page_width, page_height = 8.5 * inch, 11 * inch
    margin = .65 * inch
    document = SimpleDocTemplate(
        str(destination), pagesize=(page_width, page_height),
        leftMargin=margin, rightMargin=margin, topMargin=margin,
        bottomMargin=.65 * inch, title=title, author="Demo Script Generator",
        allowSplitting=1,
    )

    def footer(canvas, _doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#D4DEE6"))
        canvas.line(margin, 32, page_width - margin, 32)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#53697A"))
        canvas.drawString(margin, 20, "Demo Script Generator")
        canvas.drawRightString(page_width - margin, 20, str(canvas.getPageNumber()))
        canvas.restoreState()

    document.build(
        flowables(markdown, page_width - 2 * margin, styles()),
        onFirstPage=footer, onLaterPages=footer,
    )
    print(f"PDF created: {destination.resolve()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("markdown_file", type=Path)
    parser.add_argument("pdf_file", type=Path)
    args = parser.parse_args()
    if args.pdf_file.suffix.lower() != ".pdf":
        parser.error("Output must have a .pdf extension.")
    try:
        render(args.markdown_file, args.pdf_file)
    except (OSError, ValueError) as error:
        print(f"Could not render runbook: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
