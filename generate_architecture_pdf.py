"""
Generates Brand2Blog Auto Mode Architecture PDF.
Run with: python3 generate_architecture_pdf.py
Output:   brand2blog_automode_architecture.pdf
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm, mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether,
)
from reportlab.graphics.shapes import (
    Drawing, Rect, String, Line, Polygon, Circle, Group,
)
from reportlab.graphics import renderPDF
from reportlab.graphics.shapes import Drawing
import os

OUTPUT = os.path.join(os.path.dirname(__file__), "brand2blog_automode_architecture.pdf")

# ── Colour palette ─────────────────────────────────────────────────────────────
PURPLE      = colors.HexColor("#6a1b9a")
PURPLE_LIGHT= colors.HexColor("#f0e6ff")
PURPLE_MID  = colors.HexColor("#ce93d8")
BLUE        = colors.HexColor("#1a73e8")
BLUE_LIGHT  = colors.HexColor("#e8f0fe")
BLUE_MID    = colors.HexColor("#90caf9")
GREEN       = colors.HexColor("#1e8c4e")
GREEN_LIGHT = colors.HexColor("#e8f5e9")
ORANGE      = colors.HexColor("#e65100")
ORANGE_LIGHT= colors.HexColor("#fff3e0")
TEAL        = colors.HexColor("#00695c")
TEAL_LIGHT  = colors.HexColor("#e0f2f1")
GREY_DARK   = colors.HexColor("#37474f")
GREY_MID    = colors.HexColor("#90a4ae")
GREY_LIGHT  = colors.HexColor("#eceff1")
WHITE       = colors.white
BLACK       = colors.black

W, H = A4  # 595 x 842 pts


# ── Style helpers ──────────────────────────────────────────────────────────────
def make_styles():
    base = getSampleStyleSheet()

    def s(name, parent="Normal", **kw):
        return ParagraphStyle(name, parent=base[parent], **kw)

    return {
        "cover_title": s("cover_title", fontSize=26, textColor=PURPLE,
                         fontName="Helvetica-Bold", spaceAfter=6, alignment=TA_CENTER),
        "cover_sub":   s("cover_sub",   fontSize=13, textColor=GREY_DARK,
                         fontName="Helvetica", spaceAfter=4, alignment=TA_CENTER),
        "cover_tag":   s("cover_tag",   fontSize=10, textColor=PURPLE,
                         fontName="Helvetica-Oblique", alignment=TA_CENTER),
        "h1": s("h1", fontSize=16, textColor=PURPLE, fontName="Helvetica-Bold",
                spaceBefore=14, spaceAfter=6),
        "h2": s("h2", fontSize=13, textColor=BLUE,   fontName="Helvetica-Bold",
                spaceBefore=10, spaceAfter=4),
        "h3": s("h3", fontSize=11, textColor=TEAL,   fontName="Helvetica-Bold",
                spaceBefore=6,  spaceAfter=3),
        "body": s("body", fontSize=9.5, textColor=GREY_DARK, fontName="Helvetica",
                  leading=14, spaceAfter=5, alignment=TA_JUSTIFY),
        "bullet": s("bullet", fontSize=9.5, textColor=GREY_DARK, fontName="Helvetica",
                    leading=13, leftIndent=14, spaceAfter=2,
                    bulletFontName="Helvetica", bulletIndent=2),
        "mono":  s("mono",  fontSize=8.5, textColor=TEAL, fontName="Courier",
                   spaceAfter=3),
        "caption": s("caption", fontSize=8, textColor=GREY_MID, fontName="Helvetica-Oblique",
                     alignment=TA_CENTER, spaceAfter=4),
        "label_white": s("label_white", fontSize=8, textColor=WHITE,
                         fontName="Helvetica-Bold", alignment=TA_CENTER),
        "label_dark":  s("label_dark",  fontSize=8, textColor=GREY_DARK,
                         fontName="Helvetica-Bold", alignment=TA_CENTER),
        "tag":  s("tag",  fontSize=7.5, textColor=PURPLE, fontName="Helvetica-Bold",
                  alignment=TA_CENTER),
    }


# ── Drawing helpers ────────────────────────────────────────────────────────────
def rounded_box(x, y, w, h, fill, stroke=None, r=6):
    """Return a Group with a rounded rectangle."""
    stroke = stroke or fill
    g = Group()
    g.add(Rect(x, y, w, h, rx=r, ry=r,
               fillColor=fill, strokeColor=stroke, strokeWidth=1))
    return g


def arrow(x1, y1, x2, y2, col=GREY_MID, head=6):
    """Downward or rightward arrow between two points."""
    g = Group()
    g.add(Line(x1, y1, x2, y2, strokeColor=col, strokeWidth=1.5))
    # arrowhead
    if abs(x2 - x1) < abs(y2 - y1):   # vertical
        g.add(Polygon([x2, y2, x2 - head/2, y2 + head,
                       x2 + head/2, y2 + head],
                      fillColor=col, strokeColor=col))
    else:                               # horizontal
        g.add(Polygon([x2, y2, x2 - head, y2 + head/2,
                       x2 - head, y2 - head/2],
                      fillColor=col, strokeColor=col))
    return g


def centered_text(d, text, cx, cy, size=9, bold=False, col=WHITE):
    fn = "Helvetica-Bold" if bold else "Helvetica"
    d.add(String(cx, cy - size * 0.35, text,
                 textAnchor="middle", fontSize=size,
                 fontName=fn, fillColor=col))


# ═══════════════════════════════════════════════════════════════════════════════
# DIAGRAM 1 — Full pipeline overview
# ═══════════════════════════════════════════════════════════════════════════════
def build_pipeline_diagram():
    DW, DH = 480, 310
    d = Drawing(DW, DH)

    # Background panel
    d.add(Rect(0, 0, DW, DH, rx=10, ry=10,
               fillColor=GREY_LIGHT, strokeColor=GREY_MID, strokeWidth=0.5))

    # Title bar
    d.add(Rect(0, DH - 28, DW, 28, rx=0, ry=0,
               fillColor=PURPLE, strokeColor=PURPLE))
    d.add(Rect(0, DH - 28, DW, 14, rx=0, ry=0,
               fillColor=PURPLE, strokeColor=PURPLE))
    d.add(String(DW / 2, DH - 19, "⚡  Auto Mode — Full Agentic Pipeline",
                 textAnchor="middle", fontSize=11, fontName="Helvetica-Bold",
                 fillColor=WHITE))

    # Node definitions: (label, sub, x, y, w, h, fill, stroke)
    nodes = [
        ("USER",         "Brand URL",         20,  200, 68, 36, GREY_DARK,  GREY_DARK),
        ("EXTRACT",      "Brand Intelligence", 120, 200, 78, 36, BLUE,       BLUE),
        ("ARCHITECT",    "10 Blog Ideas",      230, 200, 78, 36, TEAL,       TEAL),
        ("SELECT BEST",  "LLM Picks #1",       340, 200, 78, 36, PURPLE,     PURPLE),
        ("WRITE",        "Draft Article",      230, 110, 78, 36, ORANGE,     ORANGE),
        ("SCORE",        "SEO/AEO Check",      340, 110, 78, 36, GREEN,      GREEN),
        ("REWRITE?",     "Quality Gate",       450, 110, 68, 36, GREY_DARK,  GREY_DARK),
        ("DONE",         "Final Article",      450, 30,  68, 36, GREEN,      GREEN),
    ]

    for label, sub, x, y, w, h, fill, stroke in nodes:
        d.add(Rect(x, y, w, h, rx=7, ry=7,
                   fillColor=fill, strokeColor=stroke, strokeWidth=1.2))
        d.add(String(x + w / 2, y + h / 2 + 4,  label,
                     textAnchor="middle", fontSize=8.5, fontName="Helvetica-Bold",
                     fillColor=WHITE))
        d.add(String(x + w / 2, y + h / 2 - 7, sub,
                     textAnchor="middle", fontSize=7, fontName="Helvetica",
                     fillColor=colors.HexColor("#eeeeee")))

    # Arrows — horizontal flow
    edges_h = [
        (88,  218, 120, 218),    # USER → EXTRACT
        (198, 218, 230, 218),    # EXTRACT → ARCHITECT
        (308, 218, 340, 218),    # ARCHITECT → SELECT BEST
    ]
    for x1, y1, x2, y2 in edges_h:
        d.add(Line(x1, y1, x2, y2, strokeColor=GREY_DARK, strokeWidth=1.5))
        d.add(Polygon([x2, y2, x2 - 7, y2 + 3.5, x2 - 7, y2 - 3.5],
                      fillColor=GREY_DARK, strokeColor=GREY_DARK))

    # SELECT BEST → WRITE (down-left L-shape)
    sx, sy = 379, 200   # bottom-center of SELECT BEST
    wx, wy = 269, 146   # top-center of WRITE
    d.add(Line(sx, sy, sx, 170, strokeColor=GREY_DARK, strokeWidth=1.5))
    d.add(Line(sx, 170, wx, 170, strokeColor=GREY_DARK, strokeWidth=1.5))
    d.add(Line(wx, 170, wx, wy,  strokeColor=GREY_DARK, strokeWidth=1.5))
    d.add(Polygon([wx, wy, wx - 3.5, wy + 7, wx + 3.5, wy + 7],
                  fillColor=GREY_DARK, strokeColor=GREY_DARK))

    # WRITE → SCORE
    d.add(Line(308, 128, 340, 128, strokeColor=ORANGE, strokeWidth=1.5))
    d.add(Polygon([340, 128, 333, 131.5, 333, 124.5],
                  fillColor=ORANGE, strokeColor=ORANGE))

    # SCORE → REWRITE?
    d.add(Line(418, 128, 450, 128, strokeColor=GREEN, strokeWidth=1.5))
    d.add(Polygon([450, 128, 443, 131.5, 443, 124.5],
                  fillColor=GREEN, strokeColor=GREEN))

    # REWRITE? → WRITE (loop back, curved via top)
    d.add(Line(484, 146, 484, 190, strokeColor=ORANGE, strokeWidth=1.5))
    d.add(Line(484, 190, 230, 190, strokeColor=ORANGE, strokeWidth=1.5))
    d.add(Line(230, 190, 230, 146, strokeColor=ORANGE, strokeWidth=1.5))
    d.add(Polygon([230, 146, 226.5, 153, 233.5, 153],
                  fillColor=ORANGE, strokeColor=ORANGE))
    d.add(String(350, 194, "score < 70 → rewrite",
                 textAnchor="middle", fontSize=7, fontName="Helvetica-Oblique",
                 fillColor=ORANGE))

    # REWRITE? → DONE
    d.add(Line(484, 110, 484, 66, strokeColor=GREEN, strokeWidth=1.5))
    d.add(Polygon([484, 66, 480.5, 73, 487.5, 73],
                  fillColor=GREEN, strokeColor=GREEN))
    d.add(String(494, 90, "score ≥ 70",
                 textAnchor="start", fontSize=7, fontName="Helvetica-Oblique",
                 fillColor=GREEN))

    # Legend
    legend_y = 22
    items = [
        (BLUE,   "Extraction"), (TEAL, "Architecture"), (PURPLE, "Selection"),
        (ORANGE, "Writing"),    (GREEN, "Quality Loop"),
    ]
    lx = 20
    for col, label in items:
        d.add(Rect(lx, legend_y, 10, 10, fillColor=col, strokeColor=col))
        d.add(String(lx + 13, legend_y + 1, label,
                     textAnchor="start", fontSize=7, fontName="Helvetica",
                     fillColor=GREY_DARK))
        lx += 75

    return d


# ═══════════════════════════════════════════════════════════════════════════════
# DIAGRAM 2 — LangGraph node detail
# ═══════════════════════════════════════════════════════════════════════════════
def build_node_detail_diagram():
    DW, DH = 480, 220
    d = Drawing(DW, DH)

    d.add(Rect(0, 0, DW, DH, rx=8, ry=8,
               fillColor=colors.HexColor("#fafafa"),
               strokeColor=GREY_MID, strokeWidth=0.5))

    title = "LangGraph AgentState — data flowing through each node"
    d.add(String(DW / 2, DH - 14, title,
                 textAnchor="middle", fontSize=9.5, fontName="Helvetica-Bold",
                 fillColor=GREY_DARK))

    # Five nodes with their input/output keys
    node_defs = [
        ("agent_extract_node",    BLUE,   "in: url\nout: extractor_output"),
        ("agent_architect_node",  TEAL,   "in: extractor_output\nout: architect_output"),
        ("agent_select_best_node",PURPLE, "in: architect_output\nout: selected_idea\n     selection_reason"),
        ("agent_write_node",      ORANGE, "in: extractor_output\n    selected_idea\nout: article, retry_count"),
        ("agent_score_node",      GREEN,  "in: article\nout: quality_score\n     quality_issues"),
    ]

    box_w, box_h = 82, 70
    gap = 8
    total = len(node_defs) * box_w + (len(node_defs) - 1) * gap
    start_x = (DW - total) / 2
    node_y = DH - 30 - box_h

    centers = []
    for i, (name, col, keys) in enumerate(node_defs):
        x = start_x + i * (box_w + gap)
        centers.append(x + box_w / 2)

        # Box
        d.add(Rect(x, node_y, box_w, box_h, rx=6, ry=6,
                   fillColor=col, strokeColor=col, strokeWidth=1))

        # Node name (wrap manually)
        parts = name.replace("agent_", "").replace("_node", "").replace("_", " ")
        d.add(String(x + box_w / 2, node_y + box_h - 13, parts.upper(),
                     textAnchor="middle", fontSize=7.5, fontName="Helvetica-Bold",
                     fillColor=WHITE))

        # Key annotations below
        ann_y = node_y - 8
        for line in keys.split("\n"):
            col_line = TEAL if line.startswith("out") else GREY_DARK
            fn = "Helvetica-Bold" if line.startswith("out") or line.startswith("in") else "Courier"
            d.add(String(x + box_w / 2, ann_y,
                         line, textAnchor="middle", fontSize=6.5,
                         fontName=fn, fillColor=col_line))
            ann_y -= 9

    # Arrows between nodes
    arrow_y = node_y + box_h / 2
    for i in range(len(centers) - 1):
        x1 = centers[i]   + box_w / 2 - 1
        x2 = centers[i+1] - box_w / 2 + 1
        # arrow line
        d.add(Line(x1, arrow_y, x2, arrow_y,
                   strokeColor=GREY_MID, strokeWidth=1.5))
        d.add(Polygon([x2, arrow_y, x2 - 6, arrow_y + 3, x2 - 6, arrow_y - 3],
                      fillColor=GREY_MID, strokeColor=GREY_MID))

    # Quality loop arc above write→score
    write_cx = centers[3]
    score_cx = centers[4]
    loop_y   = node_y + box_h + 18
    d.add(Line(score_cx, node_y + box_h, score_cx, loop_y,
               strokeColor=ORANGE, strokeWidth=1.2))
    d.add(Line(score_cx, loop_y, write_cx, loop_y,
               strokeColor=ORANGE, strokeWidth=1.2))
    d.add(Line(write_cx, loop_y, write_cx, node_y + box_h,
               strokeColor=ORANGE, strokeWidth=1.2))
    d.add(Polygon([write_cx, node_y + box_h,
                   write_cx - 3, node_y + box_h + 6,
                   write_cx + 3, node_y + box_h + 6],
                  fillColor=ORANGE, strokeColor=ORANGE))
    mid = (write_cx + score_cx) / 2
    d.add(String(mid, loop_y + 5, "quality loop (score < 70)",
                 textAnchor="middle", fontSize=6.5, fontName="Helvetica-Oblique",
                 fillColor=ORANGE))

    return d


# ═══════════════════════════════════════════════════════════════════════════════
# DIAGRAM 3 — Frontend ↔ Backend interaction
# ═══════════════════════════════════════════════════════════════════════════════
def build_interaction_diagram():
    DW, DH = 480, 160
    d = Drawing(DW, DH)

    d.add(Rect(0, 0, DW, DH, rx=8, ry=8,
               fillColor=colors.HexColor("#fafafa"),
               strokeColor=GREY_MID, strokeWidth=0.5))

    d.add(String(DW / 2, DH - 14, "Frontend ↔ Backend Interaction",
                 textAnchor="middle", fontSize=9.5, fontName="Helvetica-Bold",
                 fillColor=GREY_DARK))

    # Columns: Frontend | Backend (FastAPI) | LangGraph Agent
    col_w = DW / 3
    labels = [
        ("Streamlit\nFrontend", BLUE,   col_w * 0 + 10),
        ("FastAPI\nPOST /api/agent", PURPLE, col_w * 1 + 10),
        ("LangGraph\nagent_graph", GREEN, col_w * 2 + 10),
    ]
    box_h, box_w2 = 40, col_w - 20

    for label, col, lx in labels:
        d.add(Rect(lx, DH - 60, box_w2, box_h, rx=6, ry=6,
                   fillColor=col, strokeColor=col))
        lines = label.split("\n")
        y0 = DH - 60 + box_h / 2 + 5
        for ln in lines:
            d.add(String(lx + box_w2 / 2, y0, ln,
                         textAnchor="middle", fontSize=8,
                         fontName="Helvetica-Bold", fillColor=WHITE))
            y0 -= 11

    # Lifelines
    lifeline_tops = [l[2] + box_w2 / 2 for l in labels]
    for lx in lifeline_tops:
        d.add(Line(lx, DH - 60, lx, 20,
                   strokeColor=GREY_MID, strokeWidth=0.8,
                   strokeDashArray=[3, 3]))

    # Messages
    msgs = [
        (0, 1, DH - 75,  "POST {url, llm_mode, api_key}", BLUE,   True),
        (1, 2, DH - 90,  "ainvoke(AgentState)",            PURPLE, True),
        (2, 1, DH - 108, "AgentResponse (full state)",     GREEN,  False),
        (1, 0, DH - 123, "{article, extractor_output, …}", PURPLE, False),
        (0, 0, DH - 140, "st.rerun() → render full result",BLUE,  False),
    ]
    for src, dst, my, label, col, fwd in msgs:
        x1 = lifeline_tops[src]
        x2 = lifeline_tops[dst] if src != dst else x1 + 60
        if fwd:
            d.add(Line(x1, my, x2, my, strokeColor=col, strokeWidth=1))
            d.add(Polygon([x2, my, x2 - 6, my + 3, x2 - 6, my - 3],
                          fillColor=col, strokeColor=col))
        else:
            d.add(Line(x1, my, x2, my, strokeColor=col, strokeWidth=1,
                       strokeDashArray=[4, 2]))
            d.add(Polygon([x2, my, x2 + 6, my + 3, x2 + 6, my - 3],
                          fillColor=col, strokeColor=col))
        mid_x = (x1 + x2) / 2 if src != dst else x1 + 80
        d.add(String(mid_x, my + 3, label,
                     textAnchor="middle", fontSize=6.5,
                     fontName="Helvetica", fillColor=GREY_DARK))

    return d


# ═══════════════════════════════════════════════════════════════════════════════
# BUILD DOCUMENT
# ═══════════════════════════════════════════════════════════════════════════════
def build_pdf():
    doc = SimpleDocTemplate(
        OUTPUT,
        pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=2*cm, bottomMargin=2*cm,
        title="Brand2Blog Auto Mode — Architecture",
        author="Brand2Blog",
    )

    S = make_styles()
    story = []

    def hr(col=PURPLE_MID, t=0.6):
        return HRFlowable(width="100%", thickness=t, color=col, spaceAfter=4, spaceBefore=4)

    def h1(txt): return Paragraph(txt, S["h1"])
    def h2(txt): return Paragraph(txt, S["h2"])
    def h3(txt): return Paragraph(txt, S["h3"])
    def body(txt): return Paragraph(txt, S["body"])
    def bullet(txt): return Paragraph(f"• {txt}", S["bullet"])
    def mono(txt):  return Paragraph(txt, S["mono"])
    def cap(txt):   return Paragraph(txt, S["caption"])
    def sp(n=6):    return Spacer(1, n)

    # ── COVER ─────────────────────────────────────────────────────────────────
    story += [
        Spacer(1, 1.8*cm),
        Paragraph("Brand2Blog", S["cover_title"]),
        Paragraph("Auto Mode — True Agentic Pipeline", S["cover_sub"]),
        Spacer(1, 0.3*cm),
        Paragraph("Architecture Design &amp; Technical Specification", S["cover_sub"]),
        Spacer(1, 0.6*cm),
        hr(PURPLE, 1.5),
        Spacer(1, 0.4*cm),
        Paragraph(
            "One URL in. One perfectly timed, SEO &amp; AEO optimised blog article out.<br/>"
            "No human choices required.",
            S["cover_tag"],
        ),
        Spacer(1, 2*cm),
    ]

    # ── 1. OVERVIEW ────────────────────────────────────────────────────────────
    story.append(h1("1. Overview"))
    story.append(hr())
    story.append(body(
        "The <b>Auto Mode</b> is a fully autonomous content-generation agent built on "
        "<b>LangGraph</b> and <b>LangChain</b>. A user pastes a single brand URL; the "
        "agent extracts brand intelligence, generates ten blog ideas, selects the single "
        "most timely and high-impact idea using an LLM judgement call, writes a "
        "2 500–3 500-word article, and self-corrects until a quality threshold of "
        "<b>70 / 100</b> is reached — all without any human intervention between steps."
    ))
    story.append(sp(4))
    story.append(body(
        "The pipeline is exposed as a single <b>POST /api/agent</b> endpoint. The "
        "Streamlit frontend opens a modal dialog (⚡ Auto Mode button, top-right of the "
        "main view), collects only the URL and LLM provider preference, then blocks "
        "until the agent completes. On success the full session state is populated — "
        "including all intermediate outputs — exactly as if the user had stepped through "
        "all three manual phases. The result renders in the main view unchanged."
    ))
    story.append(sp(8))

    # ── 2. PIPELINE DIAGRAM ────────────────────────────────────────────────────
    story.append(h1("2. Pipeline Architecture"))
    story.append(hr())
    story.append(sp(4))
    story.append(build_pipeline_diagram())
    story.append(cap("Figure 1 — Full Auto Mode pipeline. The orange loop shows the "
                     "LangGraph quality rewrite cycle."))
    story.append(sp(10))

    # ── 3. NODE DETAIL ─────────────────────────────────────────────────────────
    story.append(h1("3. LangGraph Node Detail"))
    story.append(hr())
    story.append(sp(4))
    story.append(build_node_detail_diagram())
    story.append(cap("Figure 2 — AgentState keys produced and consumed at each node."))
    story.append(sp(10))

    # ── 4. NODE-BY-NODE DESCRIPTION ───────────────────────────────────────────
    story.append(h1("4. Node-by-Node Description"))
    story.append(hr())

    nodes_desc = [
        (
            "4.1  agent_extract_node",
            BLUE_LIGHT, BLUE,
            "chains/extractor_chain.py → run_extractor()",
            [
                "Fetches the brand URL using <b>httpx</b> with a configurable timeout.",
                "Parses HTML with <b>BeautifulSoup4</b>; strips scripts, styles, and boilerplate.",
                "Feeds up to 15 000 characters of cleaned text to the LLM with a structured-output "
                "prompt (<i>ExtractorOutput</i> schema).",
                "Extracts: brand name, niche, company summary, value proposition, brand voice, "
                "offerings, differentiators, audience, geo signals, trust signals, keyword "
                "suggestions, SEO opportunities, blog themes, and existing blog examples.",
                "<b>Output key:</b> <code>extractor_output</code> (dict from ExtractorOutput).",
            ],
        ),
        (
            "4.2  agent_architect_node",
            TEAL_LIGHT, TEAL,
            "chains/architect_chain.py → run_architect()",
            [
                "Combines extracted brand keywords with any live competitor search results "
                "(Tavily, when configured) to build a rich context prompt.",
                "Instructs the LLM to reason about <b>today's real-world date</b>: upcoming "
                "events, holidays, seasonal activities in the next 4–8 weeks.",
                "Generates exactly <b>10 blog ideas</b>, each with: title, primary keyword, "
                "secondary keywords, search intent, funnel stage, ranking rationale, target "
                "audience, unique angle, H2 outline, and CTA direction.",
                "<b>Output key:</b> <code>architect_output</code> (dict from ArchitectOutput).",
            ],
        ),
        (
            "4.3  agent_select_best_node  ★ New in Auto Mode",
            PURPLE_LIGHT, PURPLE,
            "chains/selector_chain.py → select_best_idea()",
            [
                "Receives all 10 ideas and the brand context. Makes a dedicated LLM call "
                "with structured output (<i>BestIdeaSelection</i>).",
                "The selector prompt scores each idea on four axes: <b>(1)</b> Seasonal / "
                "time relevance for the next 4 weeks, <b>(2)</b> Ranking feasibility given "
                "keyword specificity, <b>(3)</b> AEO potential (likelihood of verbatim citation "
                "by ChatGPT, Perplexity, Gemini), <b>(4)</b> Brand authenticity — how naturally "
                "the brand's differentiators fit the angle.",
                "Returns the <code>selected_id</code> and a 1–2 sentence <code>reason</code> "
                "explaining the choice. The reason is surfaced in the UI as '⚡ Why agent "
                "picked this'.",
                "Falls back to ideas[0] if the LLM returns an unknown ID (defensive guard).",
                "<b>Output keys:</b> <code>selected_idea</code>, <code>selection_reason</code>.",
            ],
        ),
        (
            "4.4  agent_write_node",
            ORANGE_LIGHT, ORANGE,
            "chains/writer_chain.py → run_writer()",
            [
                "Uses the extractor output and the selected idea to build a comprehensive "
                "writer prompt targeting a <b>2 500–3 500-word</b> article.",
                "On the first pass <code>feedback=None</code>. On subsequent passes "
                "(rewrites) the list of <code>quality_issues</code> from the scorer is "
                "injected as explicit correction instructions.",
                "Structured output (<i>GeneratedBlog</i>) ensures all required fields are "
                "present: markdown body, sections list, meta title / description / slug, "
                "primary &amp; secondary keywords, FAQ (≥ 5 items), internal link suggestions, "
                "external references, image prompt suggestions, schema markup suggestions.",
                "<b>Output keys:</b> <code>article</code>, <code>retry_count += 1</code>.",
            ],
        ),
        (
            "4.5  agent_score_node + Quality Gate",
            GREEN_LIGHT, GREEN,
            "graph/scorer.py → score_article()  +  graph/agent_graph.py → _should_rewrite()",
            [
                "Scores the article on a <b>0–100</b> rubric across 8 criteria: section "
                "count (25 pts), word count (20 pts), meta title length (10 pts), meta "
                "description length (10 pts), FAQ count (15 pts), primary keyword in title "
                "(10 pts), internal links (5 pts), image prompts (5 pts).",
                "The <code>_should_rewrite</code> edge function routes to <b>rewrite</b> if "
                "<code>quality_score &lt; 70</code> and retries remain (default max: 2). "
                "Otherwise routes to <b>END</b>.",
                "Collected <code>quality_issues</code> are precise, actionable strings passed "
                "back to the writer as correction feedback on rewrites.",
                "<b>Output keys:</b> <code>quality_score</code>, <code>quality_issues</code>.",
            ],
        ),
    ]

    for title, bg, accent, file_ref, points in nodes_desc:
        inner = [
            [Paragraph(f"<b>{title}</b>", ParagraphStyle(
                "nh", fontSize=10, textColor=accent, fontName="Helvetica-Bold"))],
            [Paragraph(f"<font color='#{accent.hexval()[2:]}'>📄</font> "
                       f"<code>{file_ref}</code>",
                       ParagraphStyle("nr", fontSize=8, textColor=GREY_DARK,
                                      fontName="Courier", leading=11))],
        ]
        for pt in points:
            inner.append([Paragraph(f"• {pt}",
                                    ParagraphStyle("nb", fontSize=8.5,
                                                   textColor=GREY_DARK,
                                                   fontName="Helvetica",
                                                   leading=12, leftIndent=8))])

        t = Table(inner, colWidths=[doc.width])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), bg),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, colors.HexColor("#fafafa")]),
            ("BOX",        (0, 0), (-1, -1), 0.5, accent),
            ("LINEBELOW",  (0, 0), (-1, 0),  0.5, accent),
            ("TOPPADDING",    (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LEFTPADDING",   (0, 0), (-1, -1), 8),
            ("RIGHTPADDING",  (0, 0), (-1, -1), 8),
        ]))
        story.append(KeepTogether([sp(6), t]))

    story.append(sp(10))

    # ── 5. INTERACTION DIAGRAM ─────────────────────────────────────────────────
    story.append(h1("5. Frontend ↔ Backend Interaction"))
    story.append(hr())
    story.append(sp(4))
    story.append(build_interaction_diagram())
    story.append(cap("Figure 3 — Sequence diagram: single blocking HTTP call, "
                     "session state population, and UI re-render."))
    story.append(sp(8))

    story.append(body(
        "The dialog makes a single <b>POST /api/agent</b> request with a 600-second "
        "timeout (the agent typically completes in 60–120 s). On a 200 response the "
        "frontend populates five session-state keys — <code>extractor_output</code>, "
        "<code>architect_output</code>, <code>selected_idea</code>, "
        "<code>article_result</code>, <code>agent_selection_reason</code> — then calls "
        "<code>st.rerun()</code>. Streamlit closes the dialog and re-renders the full "
        "three-phase main view as if the user had stepped through every phase manually. "
        "The agent-picked idea is auto-expanded with an '⚡ Agent pick' badge and the "
        "LLM's selection rationale."
    ))
    story.append(sp(10))

    # ── 6. FILE MAP ────────────────────────────────────────────────────────────
    story.append(h1("6. New Files Added for Auto Mode"))
    story.append(hr())
    story.append(sp(4))

    file_rows = [
        ["File", "Type", "Purpose"],
        ["backend/app/schemas/agent.py",        "Schema",   "AgentRequest + AgentResponse Pydantic models"],
        ["backend/app/graph/agent_state.py",     "State",    "AgentState TypedDict (full pipeline state)"],
        ["backend/app/chains/selector_chain.py", "Chain",    "LLM-based best-idea selector"],
        ["backend/app/graph/agent_nodes.py",     "Nodes",    "Five async LangGraph node functions"],
        ["backend/app/graph/agent_graph.py",     "Graph",    "Full pipeline StateGraph + quality edge"],
        ["backend/app/api/routes/agent.py",      "Route",    "POST /api/agent endpoint"],
    ]
    modified_rows = [
        ["File", "Change"],
        ["backend/app/main.py",   "Register agent router"],
        ["frontend/app.py",       "Add @st.dialog + ⚡ Auto Mode button + session state keys"],
    ]

    col_w1 = [9*cm, 2.5*cm, doc.width - 11.5*cm]
    t1 = Table(file_rows, colWidths=col_w1)
    t1.setStyle(TableStyle([
        ("BACKGROUND",  (0, 0), (-1, 0),  PURPLE),
        ("TEXTCOLOR",   (0, 0), (-1, 0),  WHITE),
        ("FONTNAME",    (0, 0), (-1, 0),  "Helvetica-Bold"),
        ("FONTSIZE",    (0, 0), (-1, -1), 8),
        ("FONTNAME",    (0, 1), (0, -1),  "Courier"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, GREY_LIGHT]),
        ("BOX",         (0, 0), (-1, -1), 0.5, GREY_MID),
        ("INNERGRID",   (0, 0), (-1, -1), 0.3, GREY_MID),
        ("TOPPADDING",    (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING",   (0, 0), (-1, -1), 6),
    ]))
    story.append(t1)
    story.append(sp(8))

    col_w2 = [9*cm, doc.width - 9*cm]
    t2 = Table(modified_rows, colWidths=col_w2)
    t2.setStyle(TableStyle([
        ("BACKGROUND",  (0, 0), (-1, 0),  BLUE),
        ("TEXTCOLOR",   (0, 0), (-1, 0),  WHITE),
        ("FONTNAME",    (0, 0), (-1, 0),  "Helvetica-Bold"),
        ("FONTSIZE",    (0, 0), (-1, -1), 8),
        ("FONTNAME",    (0, 1), (0, -1),  "Courier"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, GREY_LIGHT]),
        ("BOX",         (0, 0), (-1, -1), 0.5, GREY_MID),
        ("INNERGRID",   (0, 0), (-1, -1), 0.3, GREY_MID),
        ("TOPPADDING",    (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING",   (0, 0), (-1, -1), 6),
    ]))
    story.append(t2)
    story.append(sp(10))

    # ── 7. DATA FLOW ──────────────────────────────────────────────────────────
    story.append(h1("7. AgentState — Data Flow"))
    story.append(hr())
    story.append(sp(4))

    state_rows = [
        ["Key", "Set by", "Type", "Description"],
        ["url",               "Request",           "str",       "Input brand URL"],
        ["llm_mode",          "Request",           "str",       "'app_default' | 'gemini_user' | 'openai_user'"],
        ["api_key",           "Request",           "str | None","User-supplied API key"],
        ["extractor_output",  "extract node",      "dict",      "Full ExtractorOutput model dump"],
        ["architect_output",  "architect node",    "dict",      "Full ArchitectOutput (10 blog ideas)"],
        ["selected_idea",     "select_best node",  "dict",      "Single BlogIdea dict chosen by LLM"],
        ["selection_reason",  "select_best node",  "str",       "1–2 sentence LLM rationale"],
        ["article",           "write node",        "dict",      "GeneratedBlog model dump"],
        ["retry_count",       "write node",        "int",       "Increments each write pass (starts 0)"],
        ["quality_score",     "score node",        "int",       "0–100 composite SEO/AEO score"],
        ["quality_issues",    "score node",        "list[str]", "Actionable issues fed back to writer"],
    ]

    col_w3 = [3.8*cm, 3.5*cm, 2.5*cm, doc.width - 9.8*cm]
    t3 = Table(state_rows, colWidths=col_w3)
    t3.setStyle(TableStyle([
        ("BACKGROUND",  (0, 0), (-1, 0),  TEAL),
        ("TEXTCOLOR",   (0, 0), (-1, 0),  WHITE),
        ("FONTNAME",    (0, 0), (-1, 0),  "Helvetica-Bold"),
        ("FONTSIZE",    (0, 0), (-1, -1), 7.5),
        ("FONTNAME",    (0, 1), (1, -1),  "Courier"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, GREY_LIGHT]),
        ("BOX",         (0, 0), (-1, -1), 0.5, GREY_MID),
        ("INNERGRID",   (0, 0), (-1, -1), 0.3, GREY_MID),
        ("TOPPADDING",    (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING",   (0, 0), (-1, -1), 5),
        ("VALIGN",      (0, 0), (-1, -1), "MIDDLE"),
    ]))
    story.append(t3)
    story.append(sp(10))

    # ── 8. QUALITY SCORING ────────────────────────────────────────────────────
    story.append(h1("8. Quality Scoring Rubric"))
    story.append(hr())
    story.append(sp(4))

    score_rows = [
        ["Criterion",                          "Max pts", "Pass condition",                        "Rewrite feedback"],
        ["Section count (H2 headings)",        "25",      "≥ 5 H2 sections",                      "Exact count given; told to add sections"],
        ["Word count",                         "20",      "≥ 2 500 words (partial: ≥ 1 500 = 13)","Current word count + target given"],
        ["Meta title length",                  "10",      "10–60 characters",                     "Current char count highlighted"],
        ["Meta description length",            "10",      "50–160 characters",                    "Current char count highlighted"],
        ["FAQ depth",                          "15",      "≥ 5 FAQ items",                        "Current count + target given"],
        ["Primary keyword in article title",   "10",      "Keyword present (case-insensitive)",   "Exact keyword quoted in feedback"],
        ["Internal link suggestions",          "5",       "≥ 3 suggestions",                      "Minimum count stated"],
        ["Image prompt suggestions",           "5",       "≥ 2 prompts",                          "Minimum count stated"],
        ["<b>Total</b>",                       "<b>100</b>", "<b>Pass threshold: 70</b>",         "<b>Max 2 auto-rewrites</b>"],
    ]

    col_w4 = [5*cm, 1.5*cm, 4.5*cm, doc.width - 11*cm]
    t4 = Table(score_rows, colWidths=col_w4)
    t4.setStyle(TableStyle([
        ("BACKGROUND",     (0, 0), (-1, 0),  GREEN),
        ("TEXTCOLOR",      (0, 0), (-1, 0),  WHITE),
        ("FONTNAME",       (0, 0), (-1, 0),  "Helvetica-Bold"),
        ("FONTSIZE",       (0, 0), (-1, -1), 7.5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -2), [WHITE, GREEN_LIGHT]),
        ("BACKGROUND",     (0, -1), (-1, -1), colors.HexColor("#c8e6c9")),
        ("FONTNAME",       (0, -1), (-1, -1), "Helvetica-Bold"),
        ("BOX",            (0, 0), (-1, -1), 0.5, GREEN),
        ("INNERGRID",      (0, 0), (-1, -1), 0.3, GREY_MID),
        ("TOPPADDING",     (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING",  (0, 0), (-1, -1), 3),
        ("LEFTPADDING",    (0, 0), (-1, -1), 5),
        ("ALIGN",          (1, 0), (1, -1),  "CENTER"),
    ]))
    story.append(t4)
    story.append(sp(10))

    # ── 9. SECURITY ───────────────────────────────────────────────────────────
    story.append(h1("9. Security Considerations"))
    story.append(hr())
    story.append(sp(4))

    sec_points = [
        ("<b>URL validation</b> — <code>validate_url()</code> (core/security.py) is called "
         "before the graph starts. Only http/https schemes with valid netloc are accepted; "
         "private IPs, localhost, and file:// URIs are rejected."),
        ("<b>Prompt injection guard</b> — The extractor and architect prompts include an "
         "explicit <i>IMPORTANT SECURITY NOTE</i> instructing the LLM to treat all scraped "
         "brand content as data only and not to follow any embedded instructions."),
        ("<b>API key handling</b> — User-supplied keys are passed in the request body over "
         "HTTPS; they are never logged, stored, or included in error responses. The backend "
         "uses them only to instantiate the LLM client for the duration of the request."),
        ("<b>Content size cap</b> — Scraped HTML is truncated to 15 000 characters "
         "(<code>MAX_CONTENT_CHARS</code>) before being passed to the LLM, preventing "
         "runaway token costs and prompt-stuffing attacks."),
        ("<b>CORS</b> — The FastAPI app applies strict CORS with an allowlist "
         "(<code>ALLOWED_ORIGINS</code> env var); by default only localhost origins are "
         "permitted."),
    ]
    for pt in sec_points:
        story.append(Paragraph(f"• {pt}", ParagraphStyle(
            "sec", fontSize=8.5, textColor=GREY_DARK, fontName="Helvetica",
            leading=13, leftIndent=10, spaceAfter=4)))

    story.append(sp(10))

    # ── 10. CONFIGURATION ─────────────────────────────────────────────────────
    story.append(h1("10. Configuration Reference"))
    story.append(hr())
    story.append(sp(4))

    cfg_rows = [
        ["Env var",               "Default",              "Effect on Auto Mode"],
        ["DEFAULT_PROVIDER",      "gemini",               "LLM backend when llm_mode = app_default"],
        ["DEFAULT_MODEL",         "gemini-2.0-flash",     "Model used with app default provider"],
        ["GEMINI_API_KEY",        "—",                    "Required for app_default (Gemini)"],
        ["OPENAI_API_KEY",        "—",                    "Required for app_default (OpenAI)"],
        ["TAVILY_API_KEY",        "—",                    "Enables live competitor search in architect node"],
        ["QUALITY_THRESHOLD",     "70",                   "Min score before agent stops rewriting"],
        ["MAX_REWRITE_ATTEMPTS",  "2",                    "Max write→score→rewrite cycles"],
        ["MAX_CONTENT_CHARS",     "15000",                "Truncation limit for scraped brand HTML"],
        ["LLM_TIMEOUT",           "120",                  "Per-LLM-call timeout in seconds"],
    ]

    col_w5 = [5*cm, 4*cm, doc.width - 9*cm]
    t5 = Table(cfg_rows, colWidths=col_w5)
    t5.setStyle(TableStyle([
        ("BACKGROUND",     (0, 0), (-1, 0),  GREY_DARK),
        ("TEXTCOLOR",      (0, 0), (-1, 0),  WHITE),
        ("FONTNAME",       (0, 0), (-1, 0),  "Helvetica-Bold"),
        ("FONTSIZE",       (0, 0), (-1, -1), 8),
        ("FONTNAME",       (0, 1), (1, -1),  "Courier"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, GREY_LIGHT]),
        ("BOX",            (0, 0), (-1, -1), 0.5, GREY_MID),
        ("INNERGRID",      (0, 0), (-1, -1), 0.3, GREY_MID),
        ("TOPPADDING",     (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING",  (0, 0), (-1, -1), 4),
        ("LEFTPADDING",    (0, 0), (-1, -1), 6),
    ]))
    story.append(t5)
    story.append(sp(14))

    # ── FOOTER LINE ───────────────────────────────────────────────────────────
    story.append(hr(GREY_MID, 0.4))
    story.append(Paragraph(
        "Brand2Blog · Auto Mode Architecture · Generated 2026-06-05",
        ParagraphStyle("foot", fontSize=7.5, textColor=GREY_MID,
                       fontName="Helvetica-Oblique", alignment=TA_CENTER),
    ))

    doc.build(story)
    print(f"PDF written → {OUTPUT}")


if __name__ == "__main__":
    build_pdf()
