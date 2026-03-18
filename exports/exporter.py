"""
exports/exporter.py
Handles PDF, TXT export of the generated roadmap.
Uses character sanitization to handle em-dashes, bullets, emojis etc.
"""

import re
from datetime import datetime


# ═══════════════════════════════════════════════════════════════
# Unicode sanitizer — converts special chars to PDF-safe ASCII
# ═══════════════════════════════════════════════════════════════

def _sanitize_for_pdf(text: str) -> str:
    replacements = {
        "\u2014": "-",    # em dash
        "\u2013": "-",    # en dash
        "\u2012": "-",
        "\u2015": "-",
        "\u2018": "'",    # left single quote
        "\u2019": "'",    # right single quote
        "\u201c": '"',    # left double quote
        "\u201d": '"',    # right double quote
        "\u2022": "-",    # bullet
        "\u2023": "-",
        "\u25cf": "-",
        "\u2713": "[x]",  # check mark
        "\u2714": "[x]",
        "\u2718": "[ ]",
        "\u2192": "->",   # arrow
        "\u2190": "<-",
        "\u21d2": "=>",
        "\u2026": "...",  # ellipsis
        "\u00b7": "-",
        "\u00bb": ">>",
        "\u00ab": "<<",
        "\u2605": "*",
        "\u2606": "*",
        "\u00a0": " ",    # non-breaking space
        "\u200b": "",
        "\u2044": "/",
        "\u2039": "<",
        "\u203a": ">",
        "\u2800": " ",
        "\u25aa": "-",
        "\u25ba": ">",
        "\u00e2": "a",
        "\u0160": "S",
    }
    for char, replacement in replacements.items():
        text = text.replace(char, replacement)
    # Drop anything still outside latin-1
    text = text.encode("latin-1", errors="ignore").decode("latin-1")
    return text


def _clean_markdown(text: str) -> str:
    """Strip markdown syntax and sanitize for PDF."""
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"\*(.*?)\*", r"\1", text)
    text = re.sub(r"`(.*?)`", r"\1", text)
    text = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", text)
    text = re.sub(r"#{1,6}\s", "", text)
    text = _sanitize_for_pdf(text)
    return text.strip()


# ═══════════════════════════════════════════════════════════════
# PDF Export
# ═══════════════════════════════════════════════════════════════

def export_to_pdf(roadmap_text: str, skill_name: str) -> bytes:
    try:
        from fpdf import FPDF
    except ImportError:
        raise ImportError("fpdf2 not installed. Run: pip install fpdf2")

    safe_skill = _sanitize_for_pdf(skill_name)

    class RoadmapPDF(FPDF):
        def header(self):
            self.set_font("Helvetica", "B", 10)
            self.set_text_color(100, 100, 100)
            self.cell(0, 8, f"AI Learning Roadmap - {safe_skill}", align="C")
            self.ln(4)
            self.set_draw_color(200, 200, 200)
            self.line(10, self.get_y(), 200, self.get_y())
            self.ln(4)

        def footer(self):
            self.set_y(-15)
            self.set_font("Helvetica", "I", 8)
            self.set_text_color(150, 150, 150)
            self.cell(0, 10,
                f"Generated: {datetime.now().strftime('%B %d, %Y')} | Page {self.page_no()}",
                align="C")

    pdf = RoadmapPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    pdf.set_margins(15, 15, 15)

    # Title block
    pdf.set_font("Helvetica", "B", 22)
    pdf.set_text_color(30, 30, 30)
    pdf.ln(8)
    pdf.cell(0, 12, "30-Day Learning Roadmap", align="C")
    pdf.ln(10)
    pdf.set_font("Helvetica", "B", 26)
    pdf.set_text_color(59, 130, 246)
    pdf.cell(0, 14, safe_skill, align="C")
    pdf.ln(8)
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(120, 120, 120)
    pdf.cell(0, 8, f"Generated: {datetime.now().strftime('%B %d, %Y')}", align="C")
    pdf.ln(14)
    pdf.set_draw_color(59, 130, 246)
    pdf.set_line_width(0.5)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(10)

    # Render lines
    for line in roadmap_text.split("\n"):
        stripped = line.strip()
        if not stripped:
            pdf.ln(3)
            continue
        try:
            if stripped.startswith("## "):
                pdf.ln(4)
                pdf.set_font("Helvetica", "B", 14)
                pdf.set_text_color(59, 130, 246)
                pdf.multi_cell(0, 8, _clean_markdown(stripped[3:]))
                pdf.set_draw_color(200, 220, 255)
                pdf.line(15, pdf.get_y(), 195, pdf.get_y())
                pdf.ln(3)
            elif stripped.startswith("### "):
                pdf.ln(3)
                pdf.set_font("Helvetica", "B", 12)
                pdf.set_text_color(40, 40, 40)
                pdf.multi_cell(0, 7, _clean_markdown(stripped[4:]))
            elif stripped.startswith("#### "):
                pdf.ln(2)
                pdf.set_font("Helvetica", "B", 11)
                pdf.set_text_color(60, 60, 60)
                pdf.multi_cell(0, 6, _clean_markdown(stripped[5:]))
            elif re.match(r"^\*\*.*\*\*$", stripped):
                pdf.set_font("Helvetica", "B", 10)
                pdf.set_text_color(50, 50, 50)
                pdf.multi_cell(0, 6, _clean_markdown(stripped))
            elif stripped.startswith("- ") or stripped.startswith("* "):
                pdf.set_font("Helvetica", "", 10)
                pdf.set_text_color(60, 60, 60)
                pdf.set_x(20)
                pdf.multi_cell(0, 6, "- " + _clean_markdown(stripped[2:]))
            elif re.match(r"^\d+\.\s", stripped):
                pdf.set_font("Helvetica", "", 10)
                pdf.set_text_color(60, 60, 60)
                pdf.set_x(20)
                pdf.multi_cell(0, 6, _clean_markdown(stripped))
            elif stripped.startswith("---"):
                pdf.ln(2)
                pdf.set_draw_color(220, 220, 220)
                pdf.line(15, pdf.get_y(), 195, pdf.get_y())
                pdf.ln(2)
            else:
                clean = _clean_markdown(stripped)
                if clean:
                    pdf.set_font("Helvetica", "", 10)
                    pdf.set_text_color(60, 60, 60)
                    pdf.multi_cell(0, 6, clean)
        except Exception:
            continue  # Skip any line that causes encoding issues

    return bytes(pdf.output())


# ═══════════════════════════════════════════════════════════════
# TXT Export
# ═══════════════════════════════════════════════════════════════

def export_to_txt(roadmap_text: str, skill_name: str) -> bytes:
    header = (
        f"{'='*60}\n"
        f"  30-DAY LEARNING ROADMAP: {skill_name.upper()}\n"
        f"  Generated: {datetime.now().strftime('%B %d, %Y at %H:%M')}\n"
        f"{'='*60}\n\n"
    )
    return (header + roadmap_text).encode("utf-8")


# ═══════════════════════════════════════════════════════════════
# Filename helper
# ═══════════════════════════════════════════════════════════════

def safe_filename(skill_name: str, ext: str) -> str:
    safe = re.sub(r"[^\w\s-]", "", skill_name).strip().replace(" ", "_").lower()
    return f"roadmap_{safe}_{datetime.now().strftime('%Y%m%d')}.{ext}"
