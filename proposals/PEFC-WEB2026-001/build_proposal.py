# -*- coding: utf-8 -*-
"""Build Sitevave's PEFC-WEB2026-001 technical and commercial proposals."""

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor, Emu
from pathlib import Path

OUT = Path(r"d:\projects\sitevave\proposals\PEFC-WEB2026-001")
LOGO = Path(r"d:\projects\sitevave\public\logo.png")

NAVY = RGBColor(0x0B, 0x2A, 0x4A)
BLUE = RGBColor(0x14, 0x5C, 0x9E)
BODY = RGBColor(0x1C, 0x28, 0x33)
MUTED = RGBColor(0x5C, 0x6B, 0x78)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREEN = RGBColor(0x1B, 0x6B, 0x3A)
AMBER = RGBColor(0x8A, 0x5A, 0x00)

PAGE_W = 17.6


def shade(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    for old in tcPr.findall(qn("w:shd")):
        tcPr.remove(old)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    shd.set(qn("w:val"), "clear")
    tcPr.append(shd)


def set_borders(table, color="D5DDE3", sz="4"):
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else OxmlElement("w:tblPr")
    existing = tblPr.find(qn("w:tblBorders"))
    if existing is not None:
        tblPr.remove(existing)
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), sz)
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tblPr.append(borders)


def no_table_indent(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    tblInd = tblPr.find(qn("w:tblInd"))
    if tblInd is None:
        tblInd = OxmlElement("w:tblInd")
        tblPr.append(tblInd)
    tblInd.set(qn("w:w"), "0")
    tblInd.set(qn("w:type"), "dxa")


def widths(table, cms):
    table.autofit = False
    table.allow_autofit = False
    tbl = table._tbl
    tblPr = tbl.tblPr
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        tblPr.append(tblW)
    total = str(int(sum(cms) * 567))
    tblW.set(qn("w:w"), total)
    tblW.set(qn("w:type"), "dxa")
    grid = tbl.find(qn("w:tblGrid"))
    if grid is not None:
        for child in list(grid):
            grid.remove(child)
    else:
        grid = OxmlElement("w:tblGrid")
        tblPr.addnext(grid)
    for w in cms:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(int(w * 567)))
        grid.append(gc)
    for row in table.rows:
        tr = row._tr
        trPr = tr.get_or_add_trPr()
        if trPr.find(qn("w:cantSplit")) is None:
            trPr.append(OxmlElement("w:cantSplit"))
        for i, cell in enumerate(row.cells):
            cell.width = Cm(cms[i])
            tc = cell._tc
            tcPr = tc.get_or_add_tcPr()
            tcW = tcPr.find(qn("w:tcW"))
            if tcW is None:
                tcW = OxmlElement("w:tcW")
                tcPr.append(tcW)
            tcW.set(qn("w:w"), str(int(cms[i] * 567)))
            tcW.set(qn("w:type"), "dxa")


def cell_margins(cell, t=40, b=40, l=80, r=80):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.find(qn("w:tcMar"))
    if tcMar is None:
        tcMar = OxmlElement("w:tcMar")
        tcPr.append(tcMar)
    for m, val in (("top", t), ("left", l), ("bottom", b), ("right", r)):
        node = tcMar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tcMar.append(node)
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")


def v_align(cell, val="center"):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    vA = tcPr.find(qn("w:vAlign"))
    if vA is None:
        vA = OxmlElement("w:vAlign")
        tcPr.append(vA)
    vA.set(qn("w:val"), val)


def header_row(table):
    tr = table.rows[0]._tr
    trPr = tr.get_or_add_trPr()
    if trPr.find(qn("w:tblHeader")) is None:
        trPr.append(OxmlElement("w:tblHeader"))


def font_run(run, size, bold, color, italic=False, highlight=False):
    run.font.name = "Calibri"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs"):
        rFonts.set(qn(a), "Calibri")
    if highlight:
        run.font.highlight_color = WD_COLOR_INDEX.YELLOW


def P(doc, text="", size=10.5, bold=False, color=BODY, italic=False, space_before=0, space_after=8, align="left", highlight=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.08
    p.alignment = {
        "left": WD_ALIGN_PARAGRAPH.LEFT,
        "center": WD_ALIGN_PARAGRAPH.CENTER,
        "justify": WD_ALIGN_PARAGRAPH.JUSTIFY,
    }[align]
    if text:
        r = p.add_run(text)
        font_run(r, size, bold, color, italic, highlight)
    return p


def add_runs(p, parts):
    """parts: list of (text, size, bold, color, italic, highlight)"""
    for part in parts:
        text, size, bold, color = part[0], part[1], part[2], part[3]
        italic = part[4] if len(part) > 4 else False
        highlight = part[5] if len(part) > 5 else False
        r = p.add_run(text)
        font_run(r, size, bold, color, italic, highlight)
    return p


def H(doc, text, level=1):
    p = doc.add_paragraph()
    if level == 1:
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(6)
        size, color = 16, NAVY
    elif level == 2:
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        size, color = 13, BLUE
    else:
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        size, color = 11.5, NAVY
    p.paragraph_format.line_spacing = 1.05
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    font_run(r, size, True, color)
    return p


def bullets(doc, items, size=10.5):
    for item in items:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.55)
        p.paragraph_format.first_line_indent = Cm(-0.35)
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.05
        r = p.add_run("•  " + item)
        font_run(r, size, False, BODY)


def _write_runs(p, parts, size, bold, color):
    if isinstance(parts, str):
        parts = [(parts, size, bold, color)]
    for part in parts:
        text = part[0]
        sz = part[1] if len(part) > 1 else size
        bd = part[2] if len(part) > 2 else bold
        col = part[3] if len(part) > 3 else color
        ital = part[4] if len(part) > 4 else False
        hi = part[5] if len(part) > 5 else False
        lines = str(text).split("\n")
        for i, line in enumerate(lines):
            if i:
                p.add_run().add_break()
            r = p.add_run(line)
            font_run(r, sz, bd, col, ital, hi)


def rich_cell(cell, parts, size=9, bold=False, color=BODY, align="left", fill=None):
    if fill:
        shade(cell, fill)
    cell_margins(cell)
    v_align(cell, "center")
    p = cell.paragraphs[0]
    p.alignment = {
        "left": WD_ALIGN_PARAGRAPH.LEFT,
        "center": WD_ALIGN_PARAGRAPH.CENTER,
        "right": WD_ALIGN_PARAGRAPH.RIGHT,
    }[align]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.02
    _write_runs(p, parts, size, bold, color)
    return p


def table(doc, headers, rows, cols, header=True, font=8.5, fills=None):
    start = 1 if header else 0
    t = doc.add_table(rows=start + len(rows), cols=len(headers))
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_borders(t)
    no_table_indent(t)
    widths(t, cols)
    if header:
        header_row(t)
        for i, h in enumerate(headers):
            rich_cell(t.rows[0].cells[i], h, size=8, bold=True, color=WHITE, fill="0B2A4A")
    for r_i, row in enumerate(rows):
        fill = None
        if fills and r_i < len(fills) and fills[r_i]:
            fill = fills[r_i]
        elif r_i % 2 == 1:
            fill = "F4F7FA"
        for c_i, val in enumerate(row):
            if isinstance(val, tuple):
                rich_cell(
                    t.rows[r_i + start].cells[c_i],
                    val[0],
                    size=font,
                    bold=val[1] if len(val) > 1 else False,
                    color=val[2] if len(val) > 2 else BODY,
                    fill=val[3] if len(val) > 3 else fill,
                )
            else:
                rich_cell(t.rows[r_i + start].cells[c_i], str(val), size=font, fill=fill)
    spacer(doc, 4)
    return t


def spacer(doc, pt=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(pt)
    p.paragraph_format.line_spacing = 1
    return p


def callout(doc, title, body, fill="E8F1FB", bar="145C9E"):
    t = doc.add_table(rows=1, cols=1)
    set_borders(t, color=bar, sz="8")
    no_table_indent(t)
    widths(t, [PAGE_W])
    cell = t.cell(0, 0)
    shade(cell, fill)
    cell_margins(cell, 70, 70, 120, 120)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(title)
    font_run(r, 10, True, NAVY)
    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(2)
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.05
    r2 = p2.add_run(body)
    font_run(r2, 10, False, BODY)
    spacer(doc, 8)


def page_field(paragraph):
    run = paragraph.add_run()
    font_run(run, 8.5, False, MUTED)
    r = run._r
    b = OxmlElement("w:fldChar")
    b.set(qn("w:fldCharType"), "begin")
    i = OxmlElement("w:instrText")
    i.set(qn("xml:space"), "preserve")
    i.text = " PAGE "
    e = OxmlElement("w:fldChar")
    e.set(qn("w:fldCharType"), "end")
    r.append(b)
    r.append(i)
    r.append(e)


def setup(doc, footer_left):
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(1.7)
    section.right_margin = Cm(1.7)
    section.top_margin = Cm(1.7)
    section.bottom_margin = Cm(1.6)
    section.header_distance = Cm(0.6)
    section.footer_distance = Cm(0.5)
    section.different_first_page_header_footer = True

    header = section.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0]
    hp.paragraph_format.space_after = Pt(2)
    add_runs(hp, [
        ("Sitevave Technologies", 8.5, True, NAVY),
        ("   ·   ", 8.5, False, MUTED),
        ("PEFC-WEB2026-001", 8.5, False, BLUE),
        ("   ·   ", 8.5, False, MUTED),
        (footer_left, 8.5, False, MUTED),
    ])
    # bottom border on header paragraph
    pPr = hp._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "8")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "0B2A4A")
    pBdr.append(bottom)
    pPr.append(pBdr)

    fp = section.footer.paragraphs[0]
    fp.paragraph_format.space_before = Pt(2)
    add_runs(fp, [
        ("Prepared for PEFC International  ·  27 November 2026  ·  ", 8.5, False, MUTED),
    ])
    page_field(fp)
    pPr = fp._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    top = OxmlElement("w:top")
    top.set(qn("w:val"), "single")
    top.set(qn("w:sz"), "6")
    top.set(qn("w:space"), "1")
    top.set(qn("w:color"), "D5DDE3")
    pBdr.append(top)
    pPr.append(pBdr)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = BODY
    core = doc.core_properties
    core.author = "Sitevave Technologies"
    core.last_modified_by = "Sitevave Technologies"
    core.category = "Proposal"
    core.subject = "PEFC-WEB2026-001"
    return doc


def cover(doc, kind, subtitle):
    if LOGO.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(8)
        run = p.add_run()
        run.add_picture(str(LOGO), width=Cm(6.4))

    p = P(doc, "PROPOSAL", size=11, bold=True, color=BLUE, space_after=2)
    p.paragraph_format.space_before = Pt(8)

    t = doc.add_paragraph()
    t.paragraph_format.space_before = Pt(2)
    t.paragraph_format.space_after = Pt(2)
    t.paragraph_format.line_spacing = 0.95
    r = t.add_run("PEFC website redevelopment\nand CMS platform")
    font_run(r, 28, True, NAVY)

    P(doc, kind, size=14, bold=True, color=BLUE, space_before=6, space_after=2)
    P(doc, subtitle, size=11, color=BODY, space_after=10)

    meta = [
        ("RFP reference", "PEFC-WEB2026-001"),
        ("Issued by", "PEFC International, Geneva"),
        ("Submitted by", "Sitevave Technologies"),
        ("Primary contact", "Uthayaa"),
        ("Email", "sitevavetechnologies@gmail.com"),
        ("Phone", "+91 63697 14414"),
        ("Submission date", "27 November 2026"),
        ("Proposal language", "English"),
        ("Pricing currency", "Euro (EUR), exclusive of VAT"),
        ("Validity", "90 days, until 25 February 2027"),
    ]
    rows = [[(a, True, NAVY), b] for a, b in meta]
    table(doc, ["", ""], rows, [5.2, 12.4], header=False, font=10.5)
    # restyle first col - already built; recolor by walking
    # The helper already created it. Good enough.

    callout(
        doc,
        "Two documents, as required by section 3.1",
        "This file is one of two. The technical proposal covers the solution, the response to section 7, the delivery plan, and the team. The commercial proposal is a separate file and contains every price, the three-year total, and the assumptions behind the figures. Prices in the technical proposal are headlines only.",
    )


def status_fill(status):
    if status.startswith("Fully"):
        return "E7F5EE"
    if status.startswith("Partial"):
        return "FFF4DE"
    if status.startswith("Optional"):
        return "E8F1FB"
    return "FDECEC"


def requirement(doc, ref, title, status, price, text):
    t = doc.add_table(rows=1, cols=3)
    set_borders(t, color="E1E7ED")
    no_table_indent(t)
    widths(t, [2.3, 10.3, 5.0])
    rich_cell(t.rows[0].cells[0], ref, size=9, bold=True, color=NAVY, fill="F4F7FA")
    rich_cell(t.rows[0].cells[1], title, size=10, bold=True, color=NAVY, fill="F4F7FA")
    col = GREEN if status.startswith("Fully") else AMBER if status.startswith("Partial") else BLUE if status.startswith("Optional") else RGBColor(0x8C, 0x2F, 0x2F)
    rich_cell(t.rows[0].cells[2], status + "\n" + price, size=8, bold=True, color=col, fill=status_fill(status))
    body = doc.add_paragraph()
    body.paragraph_format.space_before = Pt(3)
    body.paragraph_format.space_after = Pt(8)
    body.paragraph_format.line_spacing = 1.08
    r = body.add_run(text)
    font_run(r, 10.5, False, BODY)


# ---------------------------------------------------------------------------
# Technical proposal
# ---------------------------------------------------------------------------

def build_technical():
    doc = Document()
    setup(doc, "Technical proposal")
    doc.core_properties.title = "Sitevave technical proposal — PEFC-WEB2026-001"
    cover(
        doc,
        "Technical proposal",
        "Redevelopment of pefc.org, a shared multi-site CMS for national members, and a phased migration off Tatamee.",
    )

    H(doc, "Contents", 1)
    for line in [
        "1.  Executive summary",
        "2.  Response to the requirements",
        "3.  Technical proposal",
        "4.  Delivery plan",
        "5.  Team, references and declarations",
    ]:
        P(doc, line, size=11, space_after=2)
    P(doc, "The commercial proposal is a separate document.", size=10.5, italic=True, color=MUTED, space_before=4)

    # 1
    H(doc, "1.  Executive summary", 1)
    P(doc, "Sitevave Technologies will replace Tatamee with one shared platform for pefc.org and PEFC’s national websites. The public sites are built in Next.js from the mock-ups and brand guidelines PEFC has already produced. Editors work in Payload CMS, an open-source system with a visual block editor, live preview, drafts, languages and permissions that the server enforces. PEFC owns the code and the Microsoft Azure subscription. There is no licence fee per site or per editor.", align="justify")
    P(doc, "The first release is pefc.org and the core platform, for launch on 29 June 2027 after a January kick-off. The ten national websites then move in four waves and are scheduled to be live by December 2028, within 18 months of that launch. Denmark can be migrated as a pilot in August 2027 without moving the pefc.org date. Tatamee and the Label Generator stay with the current provider until PEFC retires them. The new platform does not share their database, login or file bucket.", align="justify")
    P(doc, "Work is in English. Uthayaa is the project manager and is available throughout the CET working day. Migration is automated from an export supplied by the current provider. Editors review a sample and an exception report, not every page. Redirects, WCAG 2.2 AA on the shared templates, and protection against automated traffic are inside the fixed price.", align="justify")

    table(
        doc,
        ["Headline cost (detail in the commercial proposal)", "EUR, excl. VAT"],
        [
            ["pefc.org and the core multi-site CMS, fixed price", "108,000"],
            ["Ten national websites, itemised, held through Dec 2028", "104,000"],
            ["Support from August 2027, then €26,400 per calendar year", "63,800 over the comparison period"],
            ["Azure hosting, paid by PEFC to Microsoft, estimate", "12,120 over the comparison period"],
            [("Three-year total used for comparison", True, NAVY), ("287,920", True, NAVY)],
        ],
        [12.2, 5.4],
        font=9,
    )
    P(doc, "The three-year total includes the core build, all ten migrations, maintenance through 2029, and estimated Azure hosting. The Find my standard quiz and the other optional items are quoted separately and are not in that total. July 2027 support is inside the project price, so it is not billed again.", size=10, color=MUTED, space_before=0)

    callout(
        doc,
        "Deviations from the current platform, all allowed by the RFP and the 13 November Q&A",
        "We do not extend Tatamee. Search is Meilisearch, run inside PEFC’s Azure subscription, rather than Algolia. Hosting is Azure in the Netherlands (West Europe), in a subscription PEFC owns, rather than the current Google Cloud account. Automatic cross-site syndication, the quiz, a native form builder, Canva import, Microsoft Entra ID and an independent penetration test are optional and priced apart. Everything the Q&A marks as mandatory is in the fixed price.",
    )

    # 2
    H(doc, "2.  Response to the requirements", 1)
    P(doc, "Status labels follow section 3.2. “In the fixed price” means the core project or the national migration price, not an optional extra. Where the 13 November Q&A narrows a requirement, we follow the Q&A.", align="justify")

    requirement(
        doc, "7.1", "Scope and phasing",
        "Fully meets", "Fixed price",
        "The fixed price delivers pefc.org, the shared CMS, and the ability to add national sites without rebuilding the platform. National migrations are priced per site in the commercial proposal and scheduled so that all ten are live by December 2028. Dormant microsites, photo contests and the Label Generator application are out of scope. Up to twenty archive redirects for dormant PEFC International hostnames are included with pefc.org. The informational pages of labelgenerator.pefc.org are folded into pefc.org as ordinary pages, using copy supplied by PEFC. Denmark is offered as a pilot in parallel with hypercare; it does not move the 29 June 2027 launch.",
    )
    requirement(
        doc, "7.2.1", "Information architecture and navigation",
        "Fully meets", "Fixed price",
        "We start from the navigation PEFC drafted in 2026. During discovery we review it against the audiences in section 6.2 and recommend changes where a journey is hard to follow. One remote usability round, six sessions of 45 minutes, tests the navigation before it is locked. Refinements stay inside the design direction of the mock-ups. We do not restart the design.",
    )
    requirement(
        doc, "7.2.2", "Templates, blocks and main pages",
        "Fully meets", "Fixed price",
        "The eight templates in the RFP are the starting set: homepage, impact, audience, chain of custody, article, about, news and a generic content page. Editors assemble pages from a shared block library covering text, images, figures, tables, FAQs, quotes, case studies, related content, video and calls to action. They can add, remove, reorder and configure blocks without a developer. Related-content links are real relationships, so the links and their order can be migrated. The final template list is confirmed with PEFC in the design approval, with the aim of fewer templates rather than more.",
    )
    requirement(
        doc, "7.2.3", "Find my standard quiz",
        "Optional", "Not in the fixed price",
        "Not required for launch, and not included in the €108,000. If PEFC commissions it, editors maintain the questions and the result paths in the CMS, with no developer needed for later wording changes. The price is €6,800, one-off, in the commercial proposal. The navigation can reserve a place for it so adding it later does not require a redesign.",
    )
    requirement(
        doc, "7.2.4", "Other website features",
        "Fully meets", "Fixed price",
        "Included: contact forms that email a per-site address and are not stored; newsletter signup that posts to the list PEFC or the member already uses; the Find Certified iframe; links to the Label Generator; the members map and member pages; filterable resource listings; YouTube and Vimeo embeds; events with a per-day schedule, visitor time-zone display, an external registration link and an ICS file; site search; legal and privacy pages; cookie consent; and a donation page that links to or embeds PEFC’s external payment form. A future chatbot is not in this proposal.",
    )
    requirement(
        doc, "7.3.1", "Multi-site and national autonomy",
        "Fully meets", "Fixed price",
        "One CMS serves every site. A national editor sees only their site’s pages, menus, users and media. PEFC International has a central role with access to every site and to the shared design. National editors cannot change colours, type or the shared blocks. Adding a language is a central action, matching the permissions table in the RFP. A new site is a configuration task: domain, languages, users, menus and analytics. We connect domains the member already owns, issue the certificate, and send the DNS instructions. The member keeps the registrar account. No per-site licence applies as further members join.",
    )
    requirement(
        doc, "7.3.2", "Editorial features",
        "Fully meets", "Fixed price, one item optional",
        "Editors get live preview, drafts, version history, scheduled publish and unpublish, duplicate, a restorable bin, and review dates. They can prepare changes to a live page without altering the public version until they publish. Rich text pastes cleanly from Word, with headings, lists, links, tables and images. Media can be searched by name, given a caption and alt text, and replaced without changing the public URL. PDF thumbnails are generated on upload. Events support several days with different hours, entered once in a reference time zone. Menus and page structure are edited in the same place. SEO fields, including the social title, description and image, sit on each page. Cross-site reuse in the fixed price is a deliberate copy into the national site, which editors then translate. Automatic syndication with an “original was updated” notice is optional at €7,500, because the Q&A says that behaviour is not mandatory. We also include up to three days of help fitting existing copy into the new blocks. Further rewriting stays with PEFC.",
    )
    requirement(
        doc, "7.3.3", "Multilingual",
        "Fully meets", "Fixed price",
        "Belgium’s French and Dutch are first-class locales, with their own URLs, menus and hreflang. The empty German and English Belgian trees are not migrated. Interface labels (buttons, form text, shared chrome) are editable in the CMS. A translated page keeps the same block structure and stays linked to its source. pefc.org launches in English. The same language model is used, so a second language can be added later by a central administrator without a rebuild.",
    )
    requirement(
        doc, "7.3.4", "Users and access",
        "Fully meets", "Fixed price",
        "The public sites have no accounts. The back office supports invite, activation, password reset, logout and an immediate end to a session when an account is deactivated. Every back-office user has TOTP multi-factor authentication. Central administrators manage users on any site. A national administrator manages users only on their own site. The model covers the current 72 accounts and growth beyond them, with no user-based licence. Contact-form mail goes to an address set per site, with a PEFC International fallback, and is not stored in the CMS. Significant actions are written to an audit log with the user and the time. Local accounts remain available so editors without Microsoft 365 can sign in. Entra ID for PEFC staff is optional at €3,600.",
    )
    requirement(
        doc, "7.3.5", "Content types",
        "Fully meets", "Fixed price",
        "Discovery recommends which of today’s types to keep, merge or drop. The working set is pages, news, documents, events, member organisations, people, stories and a small number of shared taxonomies. Photo contests and built-in event registration are not rebuilt. Landing pages of the old campaign type become ordinary pages. The point of the model is that a case story or a spotlight is a page an editor can assemble, not a new content type that needs a developer.",
    )
    requirement(
        doc, "7.4.1", "Security",
        "Fully meets", "Fixed price; pen-test optional",
        "Forms use rate limiting, CAPTCHA and CSRF protection. Azure Front Door sits in front of every site with a WAF and bot rules, and public pages are cached so crawlers do not multiply origin cost. Admin responses are never cached on the shared CDN. Secrets live in Azure Key Vault. Editors cannot paste script. The roughly 46 existing embedded code blocks are reviewed with PEFC and are not migrated automatically. Permissions are checked on the server, so a user who cannot publish cannot publish by crafting a request. Drafts are not available by guessing a URL. Before launch we run dependency scanning, an authenticated vulnerability scan, and a manual pass on login, roles and the walls between sites. An independent penetration test is optional at €5,200. Findings classed as high are fixed before go-live.",
    )
    requirement(
        doc, "7.4.2", "Performance, caching and quality",
        "Fully meets", "Fixed price",
        "Public pages are rendered to static output and served from the CDN, so a publish does not wait on a cold server. We design the shared templates to meet Core Web Vitals on mobile for representative content: LCP under 2.5 seconds, INP under 200 milliseconds, CLS under 0.1. Pages dominated by a third-party iframe, in particular Find Certified, are reported separately and are not held to the same lab score. A published change is visible within 60 seconds in normal conditions, and within 2 minutes at the outside. That replaces the current delay of more than 30 minutes. Staging mirrors production. Releases are built and deployed by pipeline, with a short release note each time. Database backups run daily with point-in-time recovery for 14 days, plus a weekly logical dump kept for 90 days. Media is geo-redundant with 30 days of soft delete. A single site can be restored from its own export without restoring the others. Recovery point is 24 hours. Recovery time for one site’s content is 4 hours; for the whole platform, 8 hours. A restore is rehearsed before launch and twice a year after that.",
    )
    requirement(
        doc, "7.4.3", "Search engine optimisation",
        "Fully meets", "Fixed price",
        "Each page has an editable title, description, URL, canonical tag and social image. Sitemaps and robots.txt are generated per site. Language versions emit hreflang. For pefc.org and for each national launch we take the published URL list, propose the mapping, implement the 301s, and crawl the result before DNS moves. The existing redirect rules, about 530 of them, are reviewed in the same pass. Editors can add a simple redirect after launch without calling us. Post-launch we watch 404s and the main rankings for four weeks. Preserving the URLs that already rank, including Find Certified and the standards pages, is a launch criterion, not a later tidy-up.",
    )
    requirement(
        doc, "7.4.4", "Accessibility",
        "Partially meets", "Public sites fully; admin partially",
        "Shared public templates are designed and tested to WCAG 2.2 Level AA: contrast, keyboard, focus, labels, alt text, headings and forms. We test with automated checks and a manual pass with a screen reader on the main templates before launch. Editors are prompted for alt text and are steered toward a sound heading order; they remain responsible for the content they publish. The back office is Payload’s admin interface. We test the journeys editors actually use — create a page, place blocks, upload media, publish, manage a menu — and we fix barriers in those journeys. We do not claim a formal WCAG certificate for every screen of the admin chrome. An independent accessibility audit of the public site is optional at €3,400.",
    )
    requirement(
        doc, "7.4.5", "Hosting and data protection",
        "Fully meets", "Azure bill paid by PEFC",
        "The platform runs in Azure West Europe (Netherlands): application, database, media and primary backups. A backup copy sits in North Europe (Ireland). Nothing in the core platform is processed outside the EEA. Switzerland North is available if PEFC prefers Swiss residency; the Azure bill would be higher, and we would confirm the difference before anything is provisioned. The subscription is in PEFC’s name. Sitevave configures and operates it. PEFC can see the cost and can take the keys back. We sign a data processing agreement. Contact-form contents are not stored. People records are migrated only where PEFC confirms they should be published. Subprocessors for the core service are Microsoft, and the transactional email service once PEFC agrees which one. Matomo, Mailchimp, YouTube, Vimeo and Find Certified remain PEFC’s services. The optional translation feature, if switched on, uses an EU Azure OpenAI deployment named before it is enabled.",
    )
    requirement(
        doc, "7.4.6", "Monitoring",
        "Fully meets", "Inside the annual fee",
        "From launch we monitor availability, error rate, response time, certificate expiry, backup success and Azure spend. An alert fires if the hosting forecast for the month would pass €600, which is the point at which we treat bot traffic or a loop as an incident rather than a bill. We investigate technical alerts ourselves and escalate to PEFC when members or the public are affected, or when a decision is needed. The monthly note covers uptime, incidents, updates applied, spend against forecast, and development days used.",
    )
    requirement(
        doc, "7.5", "Content migration",
        "Fully meets", "Fixed price, with the assumptions in the commercial proposal",
        "The default run is published content and the media those items use. Annex A is the volume baseline: about 3,600 contents and 7,800 media files for pefc.org, and the per-site figures for the ten members. We do not migrate the bin, deleted items, or the unused third of the media library (about 8,700 files, 16.5 GB) unless PEFC lists exceptions. Drafts and unpublished items, about 18% of live records, stay out unless PEFC selects them during discovery. Each embedded block type gets one conversion rule, reviewed on a sample before the full run. Types that cannot be converted safely are listed and priced before anyone does them by hand. Validation is automatic: missing media, broken internal links, unmapped blocks, empty titles. PEFC reviews the exception report and a sample, not the whole archive. For Belgium we auto-link only the pairs Annex A already calls unambiguous: 87 news items and 36 events. Historical newsletter image URLs on cdn.pefc.org are kept working by a mapping layer for the seven resize formats. We do not switch off the shared bucket while the Label Generator still uses it.",
    )
    requirement(
        doc, "7.6", "Integrations",
        "Fully meets", "Fixed price; newsletter production optional",
        "Find Certified stays an iframe. The Label Generator is linked, not rebuilt. Each site can point its newsletter form at its own list, including Mailchimp. Matomo is loaded per site and only after consent, and PEFC keeps the central property. A national site may use its own analytics property instead. Video blocks accept YouTube and Vimeo. Contact mail is routed per site. Editors add an approved embed from a central allow-list; anything new that touches security or privacy goes through PEFC International. Producing the newsletter inside the CMS is not required and is not in the fixed price. A practical handoff that copies a news item’s title, image and link into a Mailchimp draft is optional at €4,800. A direct Dynamics 365 integration is not included.",
    )
    requirement(
        doc, "7.7", "Continuity of the Label Generator",
        "Fully meets", "Cooperation included; extra separation work is separate",
        "The new platform has its own database, accounts and storage. It does not use Tatamee logins, and it does not read the Label Generator tables. The current provider keeps the generator and the shared bucket running. During discovery we list every public URL and media path the generator and old newsletters still need, and we agree which of those the new site must answer. We will join the coordination meetings PEFC sets up. Work beyond that cooperation, including helping to split the generator onto its own platform, is quoted when the scope is known and is not started without approval.",
    )
    requirement(
        doc, "7.8", "Project organisation and deliverables",
        "Fully meets", "Fixed price",
        "Uthayaa is the single point of contact and runs the day-to-day plan. PEFC has one main contact; we do not set up a separate project with each country. The plan, the test approach, the approval points and the risk register are in section 4. Warranty on defects is 90 days from acceptance of each site and is separate from the maintenance fee. There is no gap: hypercare covers the weeks after the pefc.org launch, and the maintenance fee starts on 1 August 2027.",
    )
    requirement(
        doc, "7.9", "Maintenance, support and development after launch",
        "Fully meets", "Annual fee, see commercial proposal",
        "The annual fee is €26,400 for a full calendar year. It includes hosting management, security and software updates, monitoring, backups, bug fixes, support from 08:30 to 17:30 CET/CEST on weekdays, a monthly report, and 10 development days that PEFC prioritises. Unused days expire on 31 December. National sites are covered by the same fee as they join; there is no per-site support uplift up to 15 websites. Critical incidents outside working hours are detected by monitoring at no extra charge. Hands-on response outside those hours is €140 per hour, with a two-hour minimum, and only for a confirmed priority-1 incident. Targets are in section 4.",
    )
    requirement(
        doc, "7.10", "Documentation and training",
        "Fully meets", "Fixed price",
        "PEFC receives an editor guide it can reuse with national members, covering pages, blocks, media, menus, languages and users, plus a short guide for adding a site. Technical documentation covers architecture, the content model, integrations, Azure, deployment, backups and restore. A support guide covers how to raise a ticket and how incidents are escalated. Training is two live online sessions for PEFC International, recorded, with time for people to try the tasks. National training stays with PEFC, using those materials. Documents are in English and supplied in an editable format. We update them when a change alters an editorial workflow.",
    )
    requirement(
        doc, "8.2", "Ownership and reversibility",
        "Fully meets", "No exit fee",
        "PEFC owns the content, the media, the documentation and the code written for this project. Payload and Next.js are open source (MIT). There is no Sitevave runtime licence. The Git repository and the Azure subscription sit in PEFC’s tenancy from the first week, so access does not depend on us remaining the supplier. Content and media can be exported in JSON and original files. On exit we hand over credentials, the runbooks and a working staging deploy, and we remain available for an agreed handover period at the day rates. We do not charge a release fee.",
    )

    # 3 technical
    H(doc, "3.  Technical proposal", 1)
    H(doc, "3.1  What we will build", 2)
    P(doc, "Two applications share one database. Next.js serves the public websites. Payload CMS is the place editors log in. Both run as containers in Azure Container Apps in West Europe. PostgreSQL holds the content. Media sits in Azure Blob Storage. Azure Front Door provides TLS, caching and the WAF. Meilisearch, on the same private network, provides search. Staging is a second, smaller copy of the same shape, not a second stack per country.", align="justify")

    table(
        doc,
        ["Layer", "Role"],
        [
            ["Azure Front Door + WAF", "TLS, cache, bot rules, the 301 redirect edge, spend protection"],
            ["Next.js", "Public pages for every domain, sitemaps, preview, hreflang"],
            ["Payload CMS", "Blocks, drafts, locales, roles, audit, media, redirects"],
            ["PostgreSQL", "Content and configuration. One database, site-scoped access"],
            ["Blob Storage", "One container per site, plus one central library national editors can use but not alter"],
            ["Meilisearch", "One index per site. Optional federated index priced apart"],
            ["Key Vault, Monitor, budget alerts", "Secrets, uptime, errors, and the monthly cost watch"],
        ],
        [5.6, 12.0],
        font=9,
    )

    H(doc, "3.2  Why this and not the alternatives", 2)
    P(doc, "PEFC did not impose a product. The choice is driven by the editorial team you actually have — two people at the centre, one or two part-time editors in each country — and by the wish to leave a platform that has become expensive to change.", align="justify")
    table(
        doc,
        ["Approach", "Why it is not our recommendation"],
        [
            ["Extend Tatamee", "The RFP exists because this stack is slow and costly to change. A new theme on the same core would keep the 30-minute cache and the shared fate with the Label Generator."],
            ["WordPress multisite", "Familiar to many editors, but plugin maintenance and the blast radius of a shared admin are a poor fit for ten independent organisations."],
            ["A hosted CMS such as Contentful or Sanity", "Clear editing tools, but the bill grows with locales, users and records, and PEFC would not own the platform it edits in."],
            ["Drupal", "Strong multisite and language tools. Heavier than this editorial team needs, and slower to shape around the mock-ups."],
            ["Payload CMS and Next.js", "Open source, visual blocks, live preview, server-side permissions, no per-site fee, and a codebase any Node team can take over."],
        ],
        [4.4, 13.2],
        font=8.5,
    )
    P(doc, "Payload is the admin. Next.js is the website. Editors never touch Next.js. Developers rarely need to for a new page, because a new page is a new arrangement of blocks.", align="justify")

    H(doc, "3.3  How a national site stays independent", 2)
    P(doc, "Every content record belongs to one site. Access rules on the server add that condition to every query, so a Belgian editor cannot read or write Swedish content by calling the API directly. Central administrators are a separate role and are the only people who can see across sites. Media follows the same rule. The central library is a container of approved PEFC assets: national editors can place those files, and cannot overwrite or delete them. Replacing a file keeps the public URL, which matters for the newsletters already sent.", align="justify")
    P(doc, "Design tokens — colour, type, spacing, the logo lockup — are code and central configuration, not fields on the national site. A national team can still build a different page, because the block library is wide and the menu is theirs. Common links that must remain, such as Find Certified, are flagged as locked items in the menu so they survive a local reorganisation.", align="justify")
    P(doc, "Creating the eleventh site, when a member joins later, is a checklist rather than a project: create the site record, attach the domain, issue the certificate, invite the administrators, duplicate a starter menu, point Matomo, set the form address, and import content if there is any. For a single-language site that arrives with content already prepared, the setup fee after this contract is €4,500. A migration from a platform other than Tatamee is quoted after a short look at the source, because the export shape will differ.", align="justify")

    H(doc, "3.4  The editing experience", 2)
    P(doc, "The test we will use in the December demonstration, if we are shortlisted, is whether a non-technical editor can do the following without us in the room: create a news article, place three blocks, attach a document, preview it, and publish it to one site only. The same person should be unable to open another country’s media.", align="justify")
    bullets(doc, [
        "Preview uses the real templates, not a sketch of them.",
        "A published page can be edited as a draft and published when ready.",
        "Scheduled start and end dates are fields on the item, as they are today.",
        "The bin restores a deleted item, including its media relationship.",
        "A review date puts the item on a list the central team can work through. There is no multi-step approval workflow inside the CMS, because the Q&A says review happens outside the tool.",
        "PDF uploads receive a first-page thumbnail automatically. An editor can replace that thumbnail.",
        "Interface strings used on buttons and labels are translated in the CMS, so Belgium does not need a release to correct a word.",
    ])

    H(doc, "3.5  Search, consent, analytics and forms", 2)
    P(doc, "Search is Meilisearch, one index per site, with filters for content type and language. It is self-hosted, so the cost does not rise with the number of records the way a renewed Algolia plan would. Indexing runs when an item is published. Federated search across PEFC sites, used only when the local index has little to offer, is optional at €3,400.", align="justify")
    P(doc, "Cookie consent is a shared component, configured per site for the tags that site actually uses. Non-essential tags, including Matomo where PEFC runs it with cookies, do not fire before consent. Visitors can reopen the choice. Find Certified is classified with PEFC’s privacy lead so the iframe is not blocked by a setting that is stricter than the law requires. Each national site keeps its own privacy notice.", align="justify")
    P(doc, "A native contact form is included because the current sites need one. It emails the site’s address, stores nothing, and is rate-limited. Embedding an external form in an iframe remains available for members who prefer the tool they have. A general form builder is optional at €4,200.", align="justify")

    H(doc, "3.6  Performance and hostile traffic", 2)
    P(doc, "The current platform’s cost problem is not the human audience. pefc.org is about 26,000 visits and 44,000 page views a month after the bot traffic was cleaned up, and the national sites are smaller. The June 2026 hosting bill of about CHF 4,850 was an automated-traffic problem. The design answer is to keep anonymous traffic on the CDN. HTML for public pages is cached. Images are served in modern formats at the sizes the templates need. The application only rebuilds a page when an editor publishes it.", align="justify")
    P(doc, "Front Door’s WAF applies managed rules and a bot ruleset, with a rate limit on forms and on obvious crawlers that are not the major search engines. A budget alert at €600 in a month pages us. The hosting estimate in the commercial proposal assumes this shape: about €320 a month while only pefc.org is live, rising toward €450 a month once all ten national sites are on the platform. If real spend trends above the alert line for a reason other than a one-off incident, we tell PEFC before the bill arrives and agree what to change.", align="justify")

    H(doc, "3.7  Migration method", 2)
    P(doc, "We need a database export or read-only access, and a copy of the media bucket, from the current provider. PEFC has said it will coordinate that access. Our plan assumes a usable export within four weeks of kick-off. If it arrives later, the launch date moves by the same number of days. We will not invent a scrape of the public sites as the primary method, because drafts PEFC may want, redirects and relationships are not all visible on the public web. A public crawl is used as a check, not as the source.", align="justify")
    bullets(doc, [
        "Week 1–3 of discovery: map Tatamee types and the embedded block types to the new model. Agree the rules on a sample of about 40 items, including the heaviest article layouts.",
        "A conversion rule is accepted only when the sample renders in the new templates and the internal links resolve.",
        "The full pefc.org run happens in May 2027 against a fresh export, then a delta run in the week of launch so items edited during the freeze are not lost. The freeze is short, targeted at structural edits, and agreed in the launch plan. Ordinary news can wait or be entered in the new CMS, at PEFC’s choice.",
        "The same runner, with the site id changed, is what each national migration uses. That is why a national price is a run and a launch, not a second build.",
        "Redirects are generated from the URL annex, reviewed where an editorial judgement is required, and tested with a crawler. A redirect that lands on a 404 fails the launch check.",
        "Image URLs of the form cdn.pefc.org/igen/… stay alive through a small mapping service for the seven formats Annex A describes, until PEFC confirms that old newsletters no longer need them and the Label Generator has left the shared bucket.",
    ])

    H(doc, "3.8  Label Generator, Find Certified and the shared CDN", 2)
    P(doc, "Find Certified remains one.pefc.org inside an iframe on a page we control. We style the frame so it fits the template and does not break the cookie rules. We do not copy the certification database.", align="justify")
    P(doc, "The Label Generator keeps its login, its tables and its rendering service on the current platform. Our discovery checklist has four lines, matching section 6.1.1: we do not share accounts, we do not share the database, we do not take over the generator’s files, and we do replace the three public information pages by pages on pefc.org when PEFC supplies the copy. labelgenerator.pefc.org can then redirect. The generator application itself is untouched by our releases.", align="justify")

    H(doc, "3.9  Environments, release and source control", 2)
    P(doc, "Production and staging are separate Container Apps environments and separate databases. PEFC staff have staging accounts for acceptance testing. Editors preview a single page without a full staging copy of their site, which matches the Q&A: one staging environment is enough. Deployments are pipeline-driven from PEFC’s Git repository. A normal release is announced in the weekly note. A security fix that cannot wait is applied to staging, smoke-tested, and released the same day, with a note to the PEFC contact as it goes out.", align="justify")
    P(doc, "Shared components are released once, for every site. A feature built for one member is behind that site’s configuration and is not allowed to change another site’s templates. If a national request is useful for everyone, we say so, and PEFC decides whether it becomes part of the shared platform and which budget pays.", align="justify")

    H(doc, "3.10  Use of AI", 2)
    P(doc, "We use AI-assisted tools to draft migration maps, to propose redirect tables, to scaffold tests, and to review accessibility of components. A person on the Sitevave team checks the result before it is relied on. AI is not used to publish PEFC content, and PEFC content is not used to train a public model. The tools do not change the warranty: Sitevave is responsible for the quality, security and maintenance of the work. This is also how the fixed price stays proportionate. The design, the permissions and the launch checks are not delegated to a model.", align="justify")

    H(doc, "3.11  What we will show if shortlisted", 2)
    P(doc, "Presentations are online. If invited for 7 or 8 December 2026 we will show a configured workspace, not slides of one: two sample sites, a national user who cannot see the other site, the block editor, live preview, a French and Dutch pair, and the central media library. The workspace will use public PEFC copy already on pefc.org so the discussion is about real content rather than placeholder text.", align="justify")

    # 4 delivery
    H(doc, "4.  Delivery plan", 1)
    H(doc, "4.1  Schedule", 2)
    P(doc, "Kick-off is 11 January 2027, assuming signature by 18 December 2026. The dates below are commitments we can explain, not a wish. They assume PEFC reviews each approval pack within ten working days and the Tatamee export arrives by 6 February 2027.", align="justify")

    table(
        doc,
        ["Phase", "When", "Result"],
        [
            ["Contract", "By 18 Dec 2026", "Repository and Azure subscription opened in PEFC’s name"],
            ["Discovery", "11–29 Jan 2027", "Content model, migration sample, IA notes, updated risks. Builds on the mock-ups"],
            ["Design implementation", "1–26 Feb 2027", "Templates and blocks in the CMS. Usability sessions in the week of 16 Feb"],
            ["Design approval", "By 12 Mar 2027", "PEFC sign-off on IA, templates and block rules"],
            ["Platform build", "1 Mar–7 May 2027", "Sites, roles, languages, search, consent, integrations, audit log, preview"],
            ["pefc.org migration and QA", "10 May–18 Jun 2027", "Content, media, redirects, accessibility and security tests, UAT"],
            ["Launch", "29 Jun 2027", "DNS cutover of pefc.org"],
            ["Hypercare", "29 Jun–7 Aug 2027", "Included in the fixed price. Daily watch, then three times a week"],
            ["Denmark pilot (optional)", "Aug 2027", "Same runner as pefc.org. Does not move 29 June"],
            ["National waves", "Sep 2027–Dec 2028", "All ten sites live within 18 months of launch"],
        ],
        [4.3, 3.6, 9.7],
        font=8,
    )

    H(doc, "4.2  National waves", 2)
    P(doc, "The order is small and simple first, bilingual and very large last, so the runner is proven before it meets Belgium and Italy. PEFC can reorder a wave when a member is ready earlier or later. The price does not change with the wave.", align="justify")
    table(
        doc,
        ["Wave", "When", "Sites", "Why this order"],
        [
            ["1", "Sep–Nov 2027", "Denmark, Finland, Poland, Norway", "Single language, smaller archives, active editors"],
            ["2", "Jan–Apr 2028", "Chile, Sweden, Spain", "Mid-size archives and a larger redirect list in Spain"],
            ["3", "May–Aug 2028", "Belgium, Portugal", "Belgium is the bilingual proof. Portugal is large but one language"],
            ["4", "Sep–Dec 2028", "Italy", "Largest archive and largest URL list, with the runner already proven"],
        ],
        [1.6, 3.2, 5.6, 7.2],
        font=8,
    )
    P(doc, "Each national launch is the same shape. One week of planning through PEFC, not a workshop tour. A migration run. Five working days of user acceptance. DNS change by the member, on instructions we provide. Two weeks of hypercare. We do not open a separate project board per country.", align="justify")

    H(doc, "4.3  How we work with a small PEFC team", 2)
    P(doc, "PEFC has limited time, and the Q&A asks suppliers to carry the day-to-day coordination. Our side of that bargain:", align="justify")
    bullets(doc, [
        "One project manager, Uthayaa, on a weekly 45-minute call during the build. Fortnightly during the national waves. Monthly once the platform is in steady support.",
        "A written note every Friday by 16:00 CET: done, next, decisions needed, risks. Decisions are listed as yes-or-no questions, not open topics.",
        "Four approval packs for the core project: information architecture, design and blocks, migration rules, and launch readiness. Each pack has a ten-working-day review window.",
        "Usability testing is six sessions, not a research programme. Five or six are PEFC staff. If PEFC wants an external participant or two, we will include them in the same week.",
        "National members speak to us about their own content and UAT. Contract, priority and money stay with PEFC International, except where a member is paying for its own extra feature and PEFC has agreed we may invoice them.",
    ])
    P(doc, "Meetings are on Microsoft Teams. The repository is in PEFC’s own Azure DevOps or GitHub organisation. We will use whichever PEFC already operates. Tickets after launch go to a single shared mailbox that Uthayaa watches during the CET day.", align="justify")

    H(doc, "4.4  Time zones", 2)
    P(doc, "Sitevave is in India. That does not move the support window. From 08:30 to 17:30 CET, and the same clock in CEST, a Sitevave contact answers. In India that is early afternoon to late evening, and we staff it as a shift rather than as overtime on a European day. Development work continues on India hours overnight, which is why a Friday note can reflect work done after the weekly call. We do not schedule PEFC into evening meetings.", align="justify")

    H(doc, "4.5  Testing and acceptance", 2)
    bullets(doc, [
        "Functional tests on the editor journeys and on the walls between two sites, run by us before UAT starts.",
        "A crawler pass for broken links, redirect targets and missing titles.",
        "Lighthouse and a manual Web Vitals check on the shared templates, mobile profile.",
        "Automated accessibility checks plus a screen-reader pass on the homepage, a content page, news, search and a form.",
        "Security checks as described under requirement 7.4.1. High findings closed before launch.",
        "UAT scripts written by us, executed by PEFC, with defects returned to a single list. Critical and high defects are fixed before acceptance. Medium defects are fixed in hypercare unless PEFC prefers to accept them.",
        "A site is accepted when the launch checklist is signed or when five working days have passed with no open critical defect. Silence is not acceptance if we have not delivered the checklist.",
    ])

    H(doc, "4.6  Support targets after hypercare", 2)
    table(
        doc,
        ["Priority", "Meaning", "Response", "Target to restore"],
        [
            ["1", "A public site is down, or a security incident is active", "1 hour inside the window; detection is 24×7", "4 hours inside the window"],
            ["2", "A core editor journey is blocked, or one integration has failed", "4 hours", "2 working days"],
            ["3", "A defect with a workaround", "1 working day", "5 working days"],
            ["4", "A question or a small improvement", "2 working days", "Scheduled into the development days"],
        ],
        [2.2, 6.6, 4.6, 4.2],
        font=8,
    )
    P(doc, "Outside 08:30–17:30 CET/CEST, monitoring still pages us. If the incident is priority 1, we start work at €140 per hour with a two-hour minimum. We tell the PEFC contact when that call-out begins. Lower priorities wait for the next window. The clock uses PEFC’s public holidays only where PEFC asks us to observe them; we will agree the list at kick-off.", size=10.5, align="justify")

    H(doc, "4.7  Warranty", 2)
    P(doc, "For 90 days after acceptance of a site we correct defects against the agreed specification at no charge. A defect is behaviour that does not match the approved templates, the migration rules or the requirements we have marked as fully meeting. A change of mind, new content, and new features are not defects. They go through the development days or a quote. Warranty on pefc.org runs beside the start of the maintenance agreement; we do not bill the same fix twice. From 1 August 2027 the maintenance agreement is the operational service, and warranty remains the promise that launch defects are free.", align="justify")

    H(doc, "4.8  Responsibilities", 2)
    table(
        doc,
        ["Work", "Sitevave", "PEFC International", "National member"],
        [
            ["Project plan and weekly note", "Owns", "Reads, decides", "Consulted via PEFC"],
            ["Templates and CMS build", "Owns", "Approves packs", "—"],
            ["Which content to keep", "Advises", "Decides for pefc.org", "Decides for its site"],
            ["Running the migration", "Owns", "Supplies access via the current provider", "Available for questions"],
            ["Sample review", "Produces the sample and the exception list", "Reviews pefc.org", "Reviews its own site"],
            ["Redirect judgement calls", "Proposes the map", "Confirms where the target is an editorial choice", "Same, for its domain"],
            ["DNS", "Instructions and certificate", "pefc.org", "Its own domain"],
            ["UAT", "Scripts and fixes", "Executes for pefc.org", "Executes for its site"],
            ["Training nationals", "Materials and PEFC’s own training", "Trains members", "Attends"],
            ["Label Generator uptime", "Does not operate it", "Current provider", "—"],
        ],
        [3.8, 4.6, 4.8, 4.4],
        font=7.5,
    )

    H(doc, "4.9  Risks we will actually manage", 2)
    table(
        doc,
        ["Risk", "What we will do"],
        [
            ["The Tatamee export is late or incomplete", "Discovery includes a sample import. The schedule shifts day for day if the export misses 6 February 2027. We re-estimate only the migration work that the export cannot support, and only with approval."],
            ["Shared CDN and the Label Generator", "New stack is independent. Old igen URLs are mapped, not cut. We do not propose a date to switch off Tatamee."],
            ["PEFC review time", "Four packs, ten working days, yes-or-no questions. We do not add workshops to fill a gap."],
            ["Search rankings drop at launch", "URL map from the annex, 301s tested by a crawler, top pages treated as a launch checklist, 404s watched for four weeks."],
            ["Bot traffic and the Azure bill", "Cache, WAF, bot rules, a €600 monthly alert, and a page that does not wake the origin for anonymous reads."],
            ["Belgium’s two languages", "The model is bilingual from January, not retrofitted. Only the unambiguous pairs are auto-linked. Belgium is in wave 3 so the runner has already shipped six sites."],
            ["A member asks for a one-off feature", "PEFC approves first. We quote it. If it belongs in the shared library we say so before building a private version."],
            ["Undocumented behaviour in Tatamee", "The Q&A warns that a full inventory may not exist. The sample in discovery is where those gaps surface, while there is still time to change a rule."],
        ],
        [4.6, 13.0],
        font=8,
    )

    H(doc, "4.10  What we need from PEFC before kick-off", 2)
    bullets(doc, [
        "The Figma mock-ups and brand guidelines in the SharePoint folder named in Annex B.",
        "The URL file and the top-pages file from Annex A.",
        "A named PEFC project contact with authority to accept the four packs.",
        "An introduction to the current provider, so the export request is not the first time they hear from us.",
        "Confirmation of the Matomo site IDs and the Mailchimp audiences we should post signups to.",
    ])

    # 5 team
    H(doc, "5.  Team, references and declarations", 1)
    H(doc, "5.1  Who does the work", 2)
    P(doc, "Sitevave Technologies is an independent studio. Uthayaa leads the engagement and is the person PEFC can hold to account. Design, engineering, migration and testing are done in-house. We do not subcontract the build. The only subcontract we would add is an independent tester, and only if PEFC commissions the optional penetration test or the optional accessibility audit. That tester would be named at the time, contracted by us, and we would remain responsible for the result.", align="justify")
    P(doc, "The design and engineering specialists will be introduced to PEFC by name before kick-off, and they will attend the technical sessions. Uthayaa remains the accountable lead and will present the December demonstration.", align="justify")

    table(
        doc,
        ["Role", "Who", "Accountable for", "When PEFC can reach them"],
        [
            ["Project manager", "Uthayaa", "Plan, scope, risks, the Friday note, acceptance", "08:30–17:30 CET/CEST, weekdays"],
            ["Design", "Sitevave, named before kick-off", "Templates from the mock-ups, usability, WCAG on components", "Reviews and the usability week, on CET"],
            ["Lead engineer", "Sitevave, named before kick-off", "CMS, permissions, integrations, releases", "Technical calls on CET; build proceeds on India hours"],
            ["Migration", "Sitevave engineering", "Exports, mapping rules, redirects, exception reports", "Discovery and each migration window"],
            ["Quality", "Sitevave", "Functional, accessibility and security checks before UAT", "Before each launch"],
        ],
        [3.2, 4.0, 6.2, 4.2],
        font=8,
    )

    H(doc, "5.2  References", 2)
    P(doc, "The two projects below are live work Sitevave is accountable for. They are smaller than a ten-country CMS. They show how we design, build and hand over a site a non-technical client can run. The multi-site model itself is what we will demonstrate in December.", align="justify")
    H(doc, "Reference 1 — BS Agro Equipments", 3)
    P(doc, "https://www.bsagroequipments.com/", size=10.5, color=BLUE, space_after=4)
    P(doc, "A product site for an agricultural and industrial machinery business. It presents a large catalogue, gives visitors a direct route to enquire, and is built to be maintained without a developer for ordinary updates. It is relevant here as evidence of structured content, mobile layout and a site that had to earn trust quickly with a specialist audience.", align="justify")

    H(doc, "Reference 2 — Vinayaga School, Morepalayam", 3)
    P(doc, "https://www.vinayagaschoolmorepalayam.com/", size=10.5, color=BLUE, space_after=4)
    P(doc, "An institutional site for a school: admissions, campus, academic information and a public face that parents have to find clear. It is relevant as evidence of an information-heavy site, organised for a non-technical owner, with care for navigation and mobile use.", align="justify")

    H(doc, "5.3  Stability", 2)
    P(doc, "Sitevave Technologies is founder-led and delivers the work itself. We do not hold ISO 9001 or ISO/IEC 27001, and question 68 says those certificates are not required. Audited financial statements are not attached; question 65 says they are not required with the proposal, and PEFC may ask for more during evaluation. We will provide what we have if asked.", align="justify")
    P(doc, "The practical protections for PEFC are in the contract shape rather than in a certificate. The price for the defined scope is fixed. The repository and the Azure subscription are PEFC’s from week one. The CMS has no licence that a vendor can withdraw. A successor can run the platform because the stack is ordinary open-source software with documentation we are obliged to keep current.", align="justify")

    H(doc, "5.4  Declarations", 2)
    bullets(doc, [
        "Sitevave Technologies has not been convicted of fraud, tax evasion, corruption, collusion, serious professional misconduct or intellectual-property violations.",
        "We will sign a confidentiality agreement and a data processing agreement with PEFC International.",
        "We accept the selection process and the criteria in section 4 of the RFP.",
        "We can meet the procurement timetable. Implementation as proposed starts on 11 January 2027.",
        "All project communication will be in English.",
        "No subcontractor is proposed for the core delivery. See section 5.1 for the optional test.",
        "This proposal was prepared from the RFP of 28 October 2026 and the consolidated questions and answers of 13 November 2026. We have not relied on information that was not shared with all bidders.",
        "We understand that this proposal is not a contract, and that PEFC may amend or cancel the procurement.",
    ])

    H(doc, "5.5  Submitted by", 2)
    P(doc, "Uthayaa", size=12, bold=True, color=NAVY, space_after=0)
    P(doc, "Sitevave Technologies", space_after=0)
    P(doc, "sitevavetechnologies@gmail.com", space_after=0)
    P(doc, "+91 63697 14414", space_after=0)
    P(doc, "27 November 2026", space_after=8)
    P(doc, "Pricing, payment and the three-year total are in the commercial proposal submitted with this document.", italic=True, color=MUTED)

    path = OUT / "Sitevave_PEFC_Technical_Proposal.docx"
    doc.save(path)
    return path


# ---------------------------------------------------------------------------
# Commercial proposal
# ---------------------------------------------------------------------------

def build_commercial():
    doc = Document()
    setup(doc, "Commercial proposal")
    doc.core_properties.title = "Sitevave commercial proposal — PEFC-WEB2026-001"
    cover(
        doc,
        "Commercial proposal",
        "Fixed price for pefc.org and the core CMS, itemised national migrations, and the annual cost of running the platform. All figures are euros and exclude VAT.",
    )

    H(doc, "Contents", 1)
    for line in [
        "1.  Price summary and three-year total",
        "2.  Initial development",
        "3.  National website migrations",
        "4.  Annual maintenance, support and development",
        "5.  Hosting and third-party services",
        "6.  Optional items",
        "7.  Day rates and change control",
        "8.  Payment",
        "9.  Assumptions, exclusions and tax",
        "10. Ownership, exit and insurance",
    ]:
        P(doc, line, size=11, space_after=2)

    H(doc, "1.  Price summary and three-year total", 1)
    P(doc, "PEFC asked for a three-year view that separates the first build, the ten national migrations, the annual service, and third-party cost. The comparison period is 1 January 2027 to 31 December 2029. All ten migrations are inside that window because they are scheduled to finish by December 2028.", align="justify")

    table(
        doc,
        ["Item", "Who is paid", "EUR"],
        [
            ["pefc.org and the core CMS, fixed", "Sitevave", "108,000"],
            ["Ten national websites, fixed bands", "Sitevave", "104,000"],
            ["Maintenance and support, Aug–Dec 2027", "Sitevave", "11,000"],
            ["Maintenance, support and 10 development days, 2028", "Sitevave", "26,400"],
            ["Same annual fee, 2029, indicative", "Sitevave", "26,400"],
            ["Azure hosting estimate, 2027–2029", "Microsoft, on PEFC’s subscription", "12,120"],
            [("Three-year total for comparison", True, NAVY), ("", True, NAVY), ("287,920", True, NAVY)],
        ],
        [9.6, 5.2, 2.8],
        font=8.5,
    )
    P(doc, "Sitevave’s own fees in that total are €275,800. The remaining €12,120 is an estimate of what PEFC will pay Microsoft, not a fee we mark up. Optional items in section 6 are excluded.", size=10.5, align="justify")

    table(
        doc,
        ["Year", "Build and migrations", "Sitevave service fee", "Azure estimate", "Year total"],
        [
            ["2027", "134,700", "11,000", "1,920", "147,620"],
            ["2028", "77,300", "26,400", "4,800", "108,500"],
            ["2029", "—", "26,400", "5,400", "31,800"],
            [("Total", True, NAVY), ("212,000", True, NAVY), ("63,800", True, NAVY), ("12,120", True, NAVY), ("287,920", True, NAVY)],
        ],
        [2.4, 4.2, 4.2, 3.4, 3.4],
        font=8,
    )
    P(doc, "2027 build and migrations are the core project plus wave 1 (Denmark, Finland, Poland, Norway). 2028 is waves 2 to 4. If PEFC moves a site from one year to the other, that site’s price moves with it and the three-year sum does not change. July 2027 is hypercare inside the €108,000, which is why the 2027 service fee is five months rather than six.", size=10, color=MUTED)

    H(doc, "2.  Initial development", 1)
    P(doc, "€108,000 is a fixed price for the work below. It is not a time-and-materials estimate with a cap.", align="justify")
    table(
        doc,
        ["Included in the €108,000", "Notes"],
        [
            ["Discovery, three weeks", "On top of the mock-ups and the RFP, not a blank-page strategy project"],
            ["Information architecture review", "One usability round, six sessions"],
            ["Design implementation", "Eight templates and the block library, consistent with the mock-ups"],
            ["Multi-site CMS", "Roles, languages, preview, drafts, versions, audit log, media libraries"],
            ["pefc.org build", "Pages listed in section 7.2, except the quiz"],
            ["Integrations in section 7.6", "Find Certified iframe, Matomo, newsletter signup, video, contact mail"],
            ["Migration of published pefc.org content", "About 3,600 contents and the media they use, on the assumptions in section 9"],
            ["Redirects for pefc.org", "Including review of the existing redirect rules and up to 20 dormant-host redirects"],
            ["Security and accessibility testing", "As described in the technical proposal. Independent audits are optional"],
            ["Documentation and two training sessions", "Recorded, for PEFC International"],
            ["Launch on 29 June 2027 and hypercare to 7 August", "Includes July support, so July is not in the service fee"],
            ["90-day warranty on pefc.org", "Defects against the agreed specification"],
            ["Up to 3 days of content-fitting help", "Adapting existing copy into blocks. Not rewriting or translation"],
        ],
        [7.2, 10.4],
        font=8,
    )
    P(doc, "The price is achievable because the visual direction already exists, the CMS licence is zero, national sites reuse the same blocks, and the team doing the work is the team PEFC will meet. It is not a discounted version of a larger scope.", align="justify")

    H(doc, "3.  National website migrations", 1)
    P(doc, "Each price is the cost of configuring that site on the platform that the core project has already built, migrating its published content, implementing its redirects, supporting UAT, and providing two weeks of hypercare. It is not a new design and not a new CMS.", align="justify")
    P(doc, "Most of the effort is the same on every site. Volume changes the length of the migration run and the size of the redirect file, which is why the prices sit in bands rather than as a rate per page. Belgium is priced for two live languages. Italy is priced as the largest archive and the largest URL list. The band is fixed through December 2028.", align="justify")

    table(
        doc,
        ["Site", "Band", "Why this band", "EUR"],
        [
            ["Finland — pefc.fi", "Small", "140 contents, one language", "5,800"],
            ["Poland — pefc.pl", "Small", "260 contents, one language", "6,200"],
            ["Norway — pefc.no", "Small", "220 contents, one language", "6,200"],
            ["Denmark — pefc.dk", "Medium", "560 contents. Also the optional 2027 pilot", "8,500"],
            ["Chile — pefc.cl", "Medium", "520 contents, one language", "8,500"],
            ["Sweden — pefc.se", "Medium", "550 contents, one language", "8,500"],
            ["Spain — pefc.es", "Large", "900 contents, campaign landing pages", "11,500"],
            ["Portugal — pefc.pt", "Large", "1,600 contents, one language", "13,800"],
            ["Belgium — pefc.be", "Complex", "1,300 contents, French and Dutch", "15,800"],
            ["Italy — pefc.it", "Complex", "3,300 contents, 3,157 published URLs", "19,200"],
            [("All ten", True, NAVY), "", "", ("104,000", True, NAVY)],
        ],
        [4.4, 2.3, 8.3, 2.6],
        font=8,
    )

    H(doc, "3.1  Denmark as a pilot", 2)
    P(doc, "We recommend migrating Denmark in August 2027, during the tail of pefc.org hypercare. The purpose is to prove the national runner on a live member site while the core team is still together, before wave 1. Denmark is single-language, recently updated, and large enough (560 contents, 1,800 media files) to be a real test. The price is the same €8,500. It is not an extra. The pefc.org date stays 29 June 2027. If PEFC prefers not to pilot, Denmark stays in wave 1 at the same price.", align="justify")

    H(doc, "3.2  Websites after these ten", 2)
    bullets(doc, [
        "A new single-language site on the shared design, with content supplied in the CMS or as a clean import: €4,500 setup. No change to the annual fee until the platform passes 15 websites, at which point the fee is reviewed with PEFC rather than increased automatically.",
        "A migration from a system other than Tatamee is quoted after we see the source. The discovery for that quote is free if it takes less than a day, and otherwise is agreed first.",
        "A second language added to an existing site, configured centrally: €1,200, plus migration of that language’s content at the day rate or a fixed quote once the volume is known.",
        "Hosting may rise modestly with storage and traffic. There is still no per-site software licence.",
    ])

    H(doc, "4.  Annual maintenance, support and development", 1)
    P(doc, "Full calendar year: €26,400. Partial year 1 August 2027 to 31 December 2027: €11,000, which is five months at €2,200. July 2027 is inside the project price.", align="justify")
    table(
        doc,
        ["Included in the annual fee", "Limit"],
        [
            ["Management of the Azure environment", "PEFC holds the subscription and pays Microsoft directly"],
            ["Security patches, platform updates, bug fixes", "The stack we delivered. Tatamee is excluded"],
            ["Monitoring, backup checks, certificate renewal", "24×7 detection. Action inside the support window, plus P1 call-out"],
            ["Support for PEFC International", "08:30–17:30 CET/CEST, Monday to Friday. Members come through PEFC"],
            ["Targets in the technical proposal", "P1 to P4"],
            ["Monthly written report", "Uptime, incidents, spend, days used, days left"],
            ["Staging environment", "One staging stack, not one per country"],
            ["Development days", "10 days in each of 2028 and 2029. None in the 2027 partial fee. Unused days expire on 31 December"],
            ["National sites as they join", "No per-site uplift up to 15 websites"],
        ],
        [8.0, 9.6],
        font=8,
    )
    P(doc, "A development day is 7.5 hours of production work by the person suited to the task. PEFC chooses the work. We say if a request will take more than a day before we start it. Anything that would exceed the remaining days is quoted and waits for approval. Days are not a cash balance and are not refunded if unused.", align="justify")
    P(doc, "The fee is fixed for 2028 and indicated at the same figure for 2029. Renewal for 2030 is optional. Any change is agreed in writing and will not exceed 3% unless the scope of the service changes. We will not raise the fee because a national site has been added, inside the limit of 15 sites.", align="justify")
    P(doc, "Out-of-hours hands-on work for a confirmed priority-1 incident is €140 per hour, two-hour minimum. Detection itself is included. No other out-of-hours work is billed.", align="justify")

    H(doc, "5.  Hosting and third-party services", 1)
    P(doc, "Recommended hosting is Microsoft Azure, West Europe, in a subscription PEFC owns. We chose it because PEFC already uses Microsoft, the region is in the EEA, and Front Door gives us the cache and the bot controls that the current Google Cloud bill shows are necessary. We operate the subscription. We do not resell it.", align="justify")
    table(
        doc,
        ["Period", "Assumption", "Estimate paid to Microsoft"],
        [
            ["Jul–Dec 2027", "pefc.org only, about €320 a month", "1,920"],
            ["2028", "National sites joining, average about €400 a month", "4,800"],
            ["2029", "All ten sites, about €450 a month", "5,400"],
        ],
        [3.5, 9.5, 4.6],
        font=8.5,
    )
    P(doc, "The estimate includes Container Apps for production and staging, PostgreSQL, Blob Storage for about 50 GB of in-use media, Front Door, WAF, Key Vault, logs and bandwidth at the traffic levels in the Q&A. It will be wrong if PEFC chooses Switzerland North, if unused media is migrated after all, or if bot traffic is left uncapped. The €600 monthly alert is the control. We will not increase Sitevave’s fee because Azure was more expensive; Azure is PEFC’s bill. We will say so early enough to act.", align="justify")

    table(
        doc,
        ["Service", "Who pays", "In this proposal"],
        [
            ["Payload CMS, Next.js, Meilisearch, PostgreSQL", "No licence fee", "Included. Open source"],
            ["Azure", "PEFC, direct", "Estimate above"],
            ["Matomo", "PEFC, already", "We integrate. We do not re-sell it"],
            ["Mailchimp or a successor", "PEFC or the member", "Signup forms included. Production of newsletters is optional"],
            ["YouTube, Vimeo", "PEFC or the member", "Embeds included"],
            ["Find Certified, Label Generator", "PEFC’s other projects", "Out of scope to host or rebuild"],
            ["Domains and DNS", "Each member, and PEFC for pefc.org", "We do not register domains"],
            ["CAPTCHA (Turnstile or equivalent)", "No fee at this volume", "Included"],
            ["Cookie consent component", "No licence", "Included, configured per site"],
            ["Optional Azure OpenAI for translation", "PEFC, usage at cost", "Only if that option is switched on. EU deployment"],
        ],
        [6.4, 4.4, 6.8],
        font=8,
    )

    H(doc, "6.  Optional items", 1)
    P(doc, "None of these are required for the June 2027 launch. Each can be ordered later. Prices are fixed for the validity period of this proposal and are then re-confirmed if the surrounding platform has changed.", align="justify")
    table(
        doc,
        ["Option", "EUR once", "Recurring", "What PEFC gets"],
        [
            ["Find my standard quiz", "6,800", "None", "Questions and results edited in the CMS"],
            ["Cross-site update notices", "7,500", "None", "A national copy can subscribe to a pefc.org article and be told when the original changes, without being overwritten"],
            ["Form builder", "4,200", "None", "Editors create simple forms. Mail is still not stored in the CMS"],
            ["Canva import", "5,400", "PEFC’s own Canva plan", "Finished Canva files can be brought into the central or site library"],
            ["AI translation assist", "3,200", "Azure OpenAI at cost", "A draft translation an editor must approve. Not automatic publishing"],
            ["Search across all PEFC sites", "3,400", "None", "Offered when the local site has few results"],
            ["Mailchimp draft from a news item", "4,800", "None", "Title, image and link prepared for the existing Mailchimp account"],
            ["Entra ID for PEFC staff", "3,600", "None", "Optional SSO. National editors keep local accounts"],
            ["Independent penetration test", "5,200", "5,200 if repeated", "A named independent tester. High findings fixed before launch if ordered before UAT"],
            ["Independent WCAG audit", "3,400", "None", "Third-party review of the public templates. Not required by the RFP"],
        ],
        [5.4, 2.4, 3.2, 6.6],
        font=7.5,
    )

    H(doc, "7.  Day rates and change control", 1)
    P(doc, "Rates apply to work outside the fixed prices and outside the 10 annual development days. They also apply to a feature a national member funds itself, after PEFC has approved it. Remote delivery, euros, exclusive of VAT.", align="justify")
    table(
        doc,
        ["Role", "EUR per day"],
        [
            ["Project management", "450"],
            ["Design", "420"],
            ["Senior engineering", "480"],
            ["Engineering", "380"],
            ["Migration support", "380"],
        ],
        [10.0, 7.6],
        font=9,
    )
    bullets(doc, [
        "A day is 7.5 hours. The smallest booking is half a day.",
        "Work that will take more than one day is estimated in writing before it starts. The estimate states what is included, when it will be done, and whether it adds a licence or a hosting cost.",
        "If the work will exceed the estimate by more than 15%, we stop and ask before continuing.",
        "Nothing that adds a charge is started on a verbal request. Email from the PEFC project contact is enough for small items. A member-funded item needs PEFC’s approval and the member’s acceptance of the figure, and we then invoice the member.",
        "Rates are held until 31 December 2028 and reviewed with the annual fee after that.",
    ])

    H(doc, "8.  Payment", 1)
    H(doc, "8.1  Core project — €108,000", 2)
    table(
        doc,
        ["When", "%", "EUR", "What has happened"],
        [
            ["Contract signature", "15%", "16,200", "Kick-off can be planned. Repository and subscription are created"],
            ["Design and IA approved", "20%", "21,600", "The second approval pack is accepted"],
            ["Staging ready for UAT", "30%", "32,400", "PEFC can test pefc.org on staging"],
            ["pefc.org launch", "25%", "27,000", "29 June 2027, or the revised date if an assumption slips"],
            ["End of hypercare", "10%", "10,800", "7 August 2027, subject to no open critical defect"],
            [("Total", True, NAVY), ("100%", True, NAVY), ("108,000", True, NAVY), ""],
        ],
        [4.6, 2.0, 2.6, 8.4],
        font=8,
    )
    H(doc, "8.2  Each national site", 2)
    P(doc, "40% when PEFC confirms that site may start. 60% on acceptance of that site. We do not invoice all ten up front.", align="justify")
    H(doc, "8.3  Service fee", 2)
    P(doc, "The partial 2027 fee of €11,000 is invoiced on 1 August 2027. Full years are invoiced quarterly in advance, €6,600 a quarter, on the first working day of January, April, July and October. Out-of-hours call-out and day-rate work are invoiced monthly in arrears, with a short statement of what was done.", align="justify")
    P(doc, "Payment terms proposed: 30 days from invoice. PEFC’s own financial procedures will govern the contract, and we will align the schedule in negotiation if those procedures require a different shape. We are not asking for payment ahead of the first milestone other than the 15% at signature.", align="justify")

    H(doc, "9.  Assumptions, exclusions and tax", 1)
    H(doc, "9.1  Assumptions that hold the prices", 2)
    bullets(doc, [
        "Volumes are Annex A as at 1 October 2026. The default migration is published content and media in use. Bin, deleted items and unused media are out.",
        "If the published content PEFC chooses to keep is more than 20% above the Annex A count for that site, we stop and agree the difference before continuing. Below that threshold the band price holds.",
        "Drafts (about 12%) and unpublished items (about 6%) are out unless PEFC selects them in discovery. Selecting them counts toward the 20% threshold.",
        "The current provider supplies a usable database export and media copy by 6 February 2027. A later export moves the schedule. It does not, by itself, increase the price.",
        "Block types that fail the sample are not forced through. Manual conversion is quoted per type before it is done.",
        "PEFC and national editors make editorial decisions, write and translate copy, and choose images. Our content help is the three days named in section 2.",
        "Figma and the brand guidelines are the design baseline. A new visual identity is out of scope.",
        "Review packs are returned within ten working days. A longer delay moves the dependent date.",
        "National members apply DNS changes within five working days of receiving instructions.",
        "Belgium migrates French and Dutch only.",
        "One staging environment is sufficient.",
        "Matomo, Mailchimp, YouTube, domains, Find Certified and the Label Generator remain contracted by PEFC or the member.",
        "The project is delivered remotely. Travel, if PEFC later asks for it, is approved in advance and charged at cost.",
        "Prices hold until 25 February 2027. National band prices hold for launches through December 2028.",
    ])
    H(doc, "9.2  Excluded", 2)
    bullets(doc, [
        "The Label Generator application, Find Certified, and the certification database, other than linking and embedding as specified.",
        "Maintenance of Tatamee.",
        "Photo contests, built-in event registration, and full migration of dormant microsites.",
        "A redesign, a new brand, or a second round of user research beyond the six sessions.",
        "Writing, translation and image sourcing.",
        "The optional items in section 6, unless ordered.",
        "Damages arising from content PEFC decides to publish. We are responsible for the platform, not for editorial accuracy.",
    ])
    H(doc, "9.3  Tax", 2)
    P(doc, "All prices exclude VAT and any similar tax. Sitevave Technologies is established in India and is supplying services to PEFC International in Switzerland. We expect the supply to be treated as an export of services. No Swiss VAT is added to these figures by us. PEFC’s finance team should confirm the treatment on its side. If a tax authority requires a tax to be charged, it will be shown as a separate line and will not be hidden inside the fixed price.", align="justify")

    H(doc, "10.  Ownership, exit and insurance", 1)
    P(doc, "PEFC owns the content, the media, the documentation and the code written for this project. Third-party components are open source under permissive licences, principally MIT for Payload and Next.js. We will provide a list of those components and their licences with the technical documentation. There is no Sitevave product licence sitting underneath the websites.", align="justify")
    P(doc, "The Git repository and the Azure subscription are created in PEFC’s tenancy at the start. Sitevave has the access it needs to do the work, and that access can be removed. On exit we provide the documentation, a current copy of the code (which PEFC will already have), configuration notes, and a handover call of up to two days inside the then-current service period. Further handover time is at the day rates. There is no exit fee and no fee to export content.", align="justify")
    P(doc, "We will put professional indemnity cover in place at a level appropriate to the contract value before kick-off, and we will share the certificate during contract finalisation. We do not attach a policy to this proposal because the cover should match the contract PEFC actually wants to sign. Contract terms themselves are for the negotiation PEFC has reserved, after selection.", align="justify")

    H(doc, "Submitted by", 2)
    P(doc, "Uthayaa", size=12, bold=True, color=NAVY, space_after=0)
    P(doc, "Sitevave Technologies", space_after=0)
    P(doc, "sitevavetechnologies@gmail.com", space_after=0)
    P(doc, "+91 63697 14414", space_after=0)
    P(doc, "27 November 2026", space_after=6)
    P(doc, "This commercial proposal is valid with the technical proposal of the same date. If the two ever differ on a price, this document prevails.", italic=True, color=MUTED)

    path = OUT / "Sitevave_PEFC_Commercial_Proposal.docx"
    doc.save(path)
    return path


def build_email():
    text = """To: Hannah Prins <hannah.prins@pefc.org>
From: Uthayaa <sitevavetechnologies@gmail.com>
Subject: Proposal — PEFC website redevelopment and CMS platform (PEFC-WEB2026-001)

Dear Hannah,

Thank you for sending the request for proposals and the consolidated questions and answers of 13 November.

Please find attached Sitevave Technologies’ proposal for PEFC-WEB2026-001, in the two parts requested:

1. Technical proposal
2. Commercial proposal

The proposal is in English and priced in euros, exclusive of VAT. It covers the redevelopment of pefc.org, the shared multi-site CMS, itemised pricing for all ten national websites, and maintenance, support and development after launch.

We are available for an online presentation and a CMS demonstration on 7 or 8 December.

Kind regards,
Uthayaa
Sitevave Technologies
sitevavetechnologies@gmail.com
+91 63697 14414
"""
    path = OUT / "Email_to_Hannah_Prins.txt"
    path.write_text(text, encoding="utf-8")
    return path


if __name__ == "__main__":
    t = build_technical()
    c = build_commercial()
    e = build_email()
    print(t)
    print(c)
    print(e)
