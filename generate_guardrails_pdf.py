"""
Generates Brand2Blog Guardrails Architecture PDF.
Run with: python3 generate_guardrails_pdf.py
Output:   brand2blog_guardrails_plan.pdf
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether,
)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
import os

OUTPUT = os.path.join(os.path.dirname(__file__), "brand2blog_guardrails_plan.pdf")

W, H = A4

# ── Palette ───────────────────────────────────────────────────────────────────
PURPLE       = colors.HexColor("#6a1b9a")
PURPLE_LIGHT = colors.HexColor("#f3e5f5")
BLUE         = colors.HexColor("#1a73e8")
BLUE_LIGHT   = colors.HexColor("#e8f0fe")
GREEN        = colors.HexColor("#1e8c4e")
GREEN_LIGHT  = colors.HexColor("#e8f5e9")
ORANGE       = colors.HexColor("#e65100")
ORANGE_LIGHT = colors.HexColor("#fff3e0")
TEAL         = colors.HexColor("#00695c")
TEAL_LIGHT   = colors.HexColor("#e0f2f1")
RED          = colors.HexColor("#c62828")
RED_LIGHT    = colors.HexColor("#ffebee")
GREY_DARK    = colors.HexColor("#37474f")
GREY_MID     = colors.HexColor("#90a4ae")
GREY_LIGHT   = colors.HexColor("#eceff1")
AMBER        = colors.HexColor("#f57f17")
AMBER_LIGHT  = colors.HexColor("#fff8e1")
WHITE        = colors.white


# ── Style factory ─────────────────────────────────────────────────────────────
def make_styles():
    base = getSampleStyleSheet()

    def s(name, parent="Normal", **kw):
        return ParagraphStyle(name, parent=base[parent], **kw)

    return {
        "cover_title": s("ct", fontSize=26, textColor=PURPLE,
                         fontName="Helvetica-Bold", spaceAfter=6, alignment=TA_CENTER),
        "cover_sub":   s("cs", fontSize=13, textColor=GREY_DARK,
                         fontName="Helvetica", spaceAfter=4, alignment=TA_CENTER),
        "cover_tag":   s("ctg", fontSize=10, textColor=PURPLE,
                         fontName="Helvetica-Oblique", alignment=TA_CENTER),
        "h1": s("h1", fontSize=15, textColor=PURPLE, fontName="Helvetica-Bold",
                spaceBefore=14, spaceAfter=5),
        "h2": s("h2", fontSize=12, textColor=BLUE,   fontName="Helvetica-Bold",
                spaceBefore=9,  spaceAfter=3),
        "h3": s("h3", fontSize=10.5, textColor=TEAL, fontName="Helvetica-Bold",
                spaceBefore=6,  spaceAfter=2),
        "body": s("body", fontSize=9.5, textColor=GREY_DARK, fontName="Helvetica",
                  leading=14, spaceAfter=5, alignment=TA_JUSTIFY),
        "bullet": s("blt", fontSize=9.5, textColor=GREY_DARK, fontName="Helvetica",
                    leading=13, leftIndent=12, spaceAfter=2),
        "code":  s("code", fontSize=8, textColor=TEAL, fontName="Courier",
                   leading=12, leftIndent=14, spaceAfter=2,
                   backColor=colors.HexColor("#f5f5f5")),
        "caption": s("cap", fontSize=7.5, textColor=GREY_MID,
                     fontName="Helvetica-Oblique", alignment=TA_CENTER, spaceAfter=4),
        "mono_inline": s("mi", fontSize=8, textColor=TEAL, fontName="Courier"),
        "phase_label": s("pl", fontSize=9, textColor=WHITE,
                         fontName="Helvetica-Bold", alignment=TA_CENTER),
        "table_hdr": s("th", fontSize=8.5, textColor=WHITE,
                       fontName="Helvetica-Bold", alignment=TA_CENTER),
        "table_cell": s("tc", fontSize=8, textColor=GREY_DARK, fontName="Helvetica"),
        "verdict_text": s("vt", fontSize=9.5, textColor=GREY_DARK,
                          fontName="Helvetica-Bold", leading=14),
        "foot": s("ft", fontSize=7.5, textColor=GREY_MID,
                  fontName="Helvetica-Oblique", alignment=TA_CENTER),
    }


def hr(col=colors.HexColor("#ce93d8"), t=0.6):
    return HRFlowable(width="100%", thickness=t, color=col,
                      spaceAfter=4, spaceBefore=2)

def sp(n=6): return Spacer(1, n)


# ── Diagram helpers ───────────────────────────────────────────────────────────
def arrow_right(d, x1, y, x2, col=GREY_DARK):
    d.add(Line(x1, y, x2, y, strokeColor=col, strokeWidth=1.4))
    d.add(Polygon([x2, y, x2-6, y+3, x2-6, y-3],
                  fillColor=col, strokeColor=col))

def arrow_down(d, x, y1, y2, col=GREY_DARK):
    d.add(Line(x, y1, x, y2, strokeColor=col, strokeWidth=1.4))
    d.add(Polygon([x, y2, x-3, y2+6, x+3, y2+6],
                  fillColor=col, strokeColor=col))

def node_box(d, x, y, w, h, label, sub, fill, r=6):
    d.add(Rect(x, y, w, h, rx=r, ry=r,
               fillColor=fill, strokeColor=fill, strokeWidth=1))
    d.add(String(x+w/2, y+h/2+5, label,
                 textAnchor="middle", fontSize=8, fontName="Helvetica-Bold",
                 fillColor=WHITE))
    if sub:
        d.add(String(x+w/2, y+h/2-6, sub,
                     textAnchor="middle", fontSize=6.5, fontName="Helvetica",
                     fillColor=colors.HexColor("#eeeeee")))


# ═══════════════════════════════════════════════════════════════════════════════
# DIAGRAM A — Traces vs Spans decision matrix
# ═══════════════════════════════════════════════════════════════════════════════
def build_traces_diagram():
    DW, DH = 480, 180
    d = Drawing(DW, DH)

    d.add(Rect(0, 0, DW, DH, rx=8, ry=8,
               fillColor=colors.HexColor("#fafafa"),
               strokeColor=GREY_MID, strokeWidth=0.5))
    d.add(String(DW/2, DH-14, "Traces & Spans — What Each Layer Gives You",
                 textAnchor="middle", fontSize=10, fontName="Helvetica-Bold",
                 fillColor=GREY_DARK))

    # Three columns
    cols = [
        ("Inline AgentState\nGuardrails", BLUE,   "ENFORCE", 30),
        ("LangSmith\n(LangGraph native)", PURPLE, "OBSERVE", 180),
        ("OpenTelemetry\n(OTel / OpenLLMetry)", TEAL, "AUDIT + ALERT", 330),
    ]
    bw, bh = 120, 40
    by = DH - 70

    centers = []
    for label, col, badge, bx in cols:
        d.add(Rect(bx, by, bw, bh, rx=6, ry=6, fillColor=col, strokeColor=col))
        lines = label.split("\n")
        d.add(String(bx+bw/2, by+bh/2+6, lines[0],
                     textAnchor="middle", fontSize=8, fontName="Helvetica-Bold",
                     fillColor=WHITE))
        d.add(String(bx+bw/2, by+bh/2-5, lines[1] if len(lines)>1 else "",
                     textAnchor="middle", fontSize=7, fontName="Helvetica",
                     fillColor=colors.HexColor("#eeeeee")))
        # Badge
        d.add(Rect(bx+20, by+bh+4, bw-40, 14, rx=3, ry=3,
                   fillColor=col, strokeColor=col))
        d.add(String(bx+bw/2, by+bh+9, badge,
                     textAnchor="middle", fontSize=6.5, fontName="Helvetica-Bold",
                     fillColor=WHITE))
        centers.append(bx + bw/2)

    # Capability dots below
    caps = [
        ("Stop runaway loop",      True,  True,  True),
        ("Enforce node sequence",  True,  False, False),
        ("Detect goal drift",      True,  True,  True),
        ("Track token budget",     True,  True,  True),
        ("Debug why it drifted",   False, True,  True),
        ("Production alerting",    False, False, True),
    ]
    cy = by - 18
    for cap_label, c1, c2, c3 in caps:
        d.add(String(25, cy, cap_label,
                     textAnchor="start", fontSize=7, fontName="Helvetica",
                     fillColor=GREY_DARK))
        for val, cx in zip([c1, c2, c3], centers):
            sym = "✓" if val else "–"
            col = GREEN if val else GREY_MID
            d.add(String(cx, cy, sym,
                         textAnchor="middle", fontSize=8,
                         fontName="Helvetica-Bold", fillColor=col))
        cy -= 12

    return d


# ═══════════════════════════════════════════════════════════════════════════════
# DIAGRAM B — Guardrail injection points in the pipeline
# ═══════════════════════════════════════════════════════════════════════════════
def build_injection_diagram():
    DW, DH = 480, 200
    d = Drawing(DW, DH)

    d.add(Rect(0, 0, DW, DH, rx=8, ry=8,
               fillColor=colors.HexColor("#fafafa"),
               strokeColor=GREY_MID, strokeWidth=0.5))
    d.add(String(DW/2, DH-14, "Guardrail Injection Points in the Agent Pipeline",
                 textAnchor="middle", fontSize=10, fontName="Helvetica-Bold",
                 fillColor=GREY_DARK))

    # Main pipeline nodes
    pipeline = [
        ("EXTRACT",       BLUE,   30,  120),
        ("ARCHITECT",     TEAL,   125, 120),
        ("SELECT BEST",   PURPLE, 220, 120),
        ("WRITE",         ORANGE, 315, 120),
        ("SCORE",         GREEN,  410, 120),
    ]
    nw, nh = 80, 34
    for label, col, nx, ny in pipeline:
        node_box(d, nx, ny, nw, nh, label, "", col)

    # Arrows between pipeline nodes
    arrow_pairs = [(110,137,125,137),(205,137,220,137),(305,137,315,137),(395,137,410,137)]
    for x1,y,x2,_ in arrow_pairs:
        arrow_right(d, x1, y, x2)

    # Guardrail shields above each node
    guards = [
        (30,  120, "Sequence\nCheck",    RED),
        (125, 120, "Sequence\nCheck",    RED),
        (220, 120, "Goal\nFingerprint",  AMBER),
        (315, 120, "Token\nBudget",      AMBER),
        (410, 120, "Loop\nDetection",    RED),
    ]
    for nx, ny, glabel, gcol in guards:
        gx = nx + nw/2 - 28
        gy = ny + nh + 6
        # Shield shape (simplified as small rect with indicator)
        d.add(Rect(gx, gy, 56, 22, rx=4, ry=4,
                   fillColor=gcol, strokeColor=gcol, strokeWidth=0))
        lines = glabel.split("\n")
        d.add(String(gx+28, gy+14, lines[0],
                     textAnchor="middle", fontSize=6.5,
                     fontName="Helvetica-Bold", fillColor=WHITE))
        if len(lines) > 1:
            d.add(String(gx+28, gy+4, lines[1],
                         textAnchor="middle", fontSize=6.5,
                         fontName="Helvetica-Bold", fillColor=WHITE))
        # Connector
        mid_x = nx + nw/2
        d.add(Line(mid_x, ny+nh, mid_x, gy+22,
                   strokeColor=gcol, strokeWidth=0.8, strokeDashArray=[2,2]))

    # Quality loop annotation
    d.add(Line(315, 120, 315, 95, strokeColor=ORANGE, strokeWidth=1))
    d.add(Line(315, 95, 450, 95, strokeColor=ORANGE, strokeWidth=1))
    d.add(Line(450, 95, 450, 120, strokeColor=ORANGE, strokeWidth=1))
    d.add(String(382, 89, "stagnation + issue-hash check",
                 textAnchor="middle", fontSize=6.5, fontName="Helvetica-Oblique",
                 fillColor=ORANGE))

    # Goal drift check after write
    d.add(Line(355, 120, 355, 62, strokeColor=AMBER, strokeWidth=1,
               strokeDashArray=[3,2]))
    d.add(String(355, 56, "goal drift check", textAnchor="middle",
                 fontSize=6.5, fontName="Helvetica-Oblique", fillColor=AMBER))

    # Legend
    legend_items = [(RED, "Sequence / Loop"), (AMBER, "Goal / Token"), (ORANGE, "Rewrite loop")]
    lx = 20
    for col, label in legend_items:
        d.add(Rect(lx, 12, 10, 10, fillColor=col, strokeColor=col))
        d.add(String(lx+13, 13, label, textAnchor="start", fontSize=7,
                     fontName="Helvetica", fillColor=GREY_DARK))
        lx += 120

    return d


# ═══════════════════════════════════════════════════════════════════════════════
# DIAGRAM C — Three-phase implementation timeline
# ═══════════════════════════════════════════════════════════════════════════════
def build_phases_diagram():
    DW, DH = 480, 110
    d = Drawing(DW, DH)

    d.add(Rect(0, 0, DW, DH, rx=8, ry=8,
               fillColor=colors.HexColor("#fafafa"),
               strokeColor=GREY_MID, strokeWidth=0.5))
    d.add(String(DW/2, DH-14, "Implementation Phases",
                 textAnchor="middle", fontSize=10, fontName="Helvetica-Bold",
                 fillColor=GREY_DARK))

    phases = [
        ("Phase 1",  "Inline Guardrails",    "~1 day",   "AgentState + guardrails.py", BLUE,   14),
        ("Phase 2",  "LangSmith",            "~30 min",  "Env vars only, zero code",   PURPLE, 168),
        ("Phase 3",  "OpenTelemetry",        "~2-3 days","OTel spans per node",        TEAL,   322),
    ]

    for badge, title, effort, sub, col, px in phases:
        # Phase box
        d.add(Rect(px, 30, 140, 52, rx=6, ry=6, fillColor=col, strokeColor=col))
        d.add(String(px+70, 74, badge,
                     textAnchor="middle", fontSize=9, fontName="Helvetica-Bold",
                     fillColor=WHITE))
        d.add(String(px+70, 62, title,
                     textAnchor="middle", fontSize=8, fontName="Helvetica-Bold",
                     fillColor=WHITE))
        d.add(String(px+70, 50, effort,
                     textAnchor="middle", fontSize=7.5, fontName="Helvetica",
                     fillColor=colors.HexColor("#eeeeee")))
        d.add(String(px+70, 38, sub,
                     textAnchor="middle", fontSize=6.5, fontName="Helvetica-Oblique",
                     fillColor=colors.HexColor("#eeeeee")))
        # Effort pill
        d.add(Rect(px+30, 14, 80, 12, rx=6, ry=6,
                   fillColor=col, strokeColor=col))
        d.add(String(px+70, 18, "Recommended →" if px == 14 else ("Quick win →" if px == 168 else "When scaling"),
                     textAnchor="middle", fontSize=6, fontName="Helvetica-Bold",
                     fillColor=WHITE))

    # Arrows between phases
    for ax in [154, 308]:
        d.add(Line(ax, 56, ax+14, 56, strokeColor=GREY_MID, strokeWidth=1.5))
        d.add(Polygon([ax+14, 56, ax+8, 59, ax+8, 53],
                      fillColor=GREY_MID, strokeColor=GREY_MID))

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
        title="Brand2Blog — Agentic Guardrails Plan",
        author="Brand2Blog",
    )

    S = make_styles()
    story = []

    def h1(t): return Paragraph(t, S["h1"])
    def h2(t): return Paragraph(t, S["h2"])
    def h3(t): return Paragraph(t, S["h3"])
    def body(t): return Paragraph(t, S["body"])
    def blt(t):  return Paragraph(f"• {t}", S["bullet"])
    def code(t): return Paragraph(t, S["code"])
    def cap(t):  return Paragraph(t, S["caption"])

    # ── COVER ─────────────────────────────────────────────────────────────────
    story += [
        Spacer(1, 1.6*cm),
        Paragraph("Brand2Blog", S["cover_title"]),
        Paragraph("Agentic Guardrails — Design &amp; Implementation Plan", S["cover_sub"]),
        Spacer(1, 0.3*cm),
        HRFlowable(width="100%", thickness=1.5, color=PURPLE,
                   spaceAfter=6, spaceBefore=6),
        Spacer(1, 0.3*cm),
        Paragraph(
            "Goal drift · Tool-use sequence · Loop detection · Token budget<br/>"
            "Traces &amp; Spans — the easy way and the right way",
            S["cover_tag"],
        ),
        Spacer(1, 1.8*cm),
    ]

    # ── 1. TRACES & SPANS ─────────────────────────────────────────────────────
    story.append(h1("1. Do We Need Traces &amp; Spans?"))
    story.append(hr())
    story.append(body(
        "<b>Short answer:</b> Not to <i>enforce</i> guardrails — but yes to <i>observe "
        "and debug</i> them. Guardrail enforcement lives in <code>AgentState</code> and "
        "node logic. Traces and spans are the layer that makes failures visible, "
        "queryable, and alertable in production."
    ))
    story.append(sp(6))
    story.append(build_traces_diagram())
    story.append(cap("Figure 1 — What each observability layer gives you. "
                     "Inline guardrails enforce; LangSmith observes; OTel audits and alerts."))
    story.append(sp(8))

    # Verdict table
    verdict_rows = [
        ["Concern",                     "Inline AgentState",      "LangSmith",       "OpenTelemetry"],
        ["Stop a runaway loop",         "✓ counter + stagnation", "✓ visible",       "✓ alertable"],
        ["Enforce node sequence",       "✓ key assertions",       "observation only","observation only"],
        ["Detect goal drift",           "✓ hash / LLM check",     "✓ visible",       "✓ alertable"],
        ["Track token budget",          "✓ usage_metadata",       "✓ aggregated",    "✓ alertable"],
        ["Debug why it drifted",        "✗ flying blind",         "✓ full prompts",  "✓ full context"],
        ["Production alerting",         "✗",                      "partial",         "✓"],
        ["Setup effort",                "~1 day coding",          "~30 min env vars","~2-3 days"],
    ]

    col_w = [4.5*cm, 4*cm, 3.5*cm, doc.width - 12*cm]
    t = Table(verdict_rows, colWidths=col_w)
    t.setStyle(TableStyle([
        ("BACKGROUND",     (0,0), (-1,0),  GREY_DARK),
        ("TEXTCOLOR",      (0,0), (-1,0),  WHITE),
        ("FONTNAME",       (0,0), (-1,0),  "Helvetica-Bold"),
        ("FONTSIZE",       (0,0), (-1,-1), 8),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, GREY_LIGHT]),
        ("BACKGROUND",     (0,-1),(-1,-1), AMBER_LIGHT),
        ("BOX",            (0,0), (-1,-1), 0.5, GREY_MID),
        ("INNERGRID",      (0,0), (-1,-1), 0.3, GREY_MID),
        ("TOPPADDING",     (0,0), (-1,-1), 4),
        ("BOTTOMPADDING",  (0,0), (-1,-1), 4),
        ("LEFTPADDING",    (0,0), (-1,-1), 6),
        ("VALIGN",         (0,0), (-1,-1), "MIDDLE"),
    ]))
    story.append(KeepTogether([sp(4), t]))
    story.append(sp(10))

    # ── 2. GUARDRAIL INJECTION POINTS ─────────────────────────────────────────
    story.append(h1("2. Guardrail Injection Points"))
    story.append(hr())
    story.append(sp(4))
    story.append(build_injection_diagram())
    story.append(cap("Figure 2 — Where each guardrail type hooks into the pipeline. "
                     "Red = sequence/loop enforcement; Amber = goal/token checks; "
                     "Orange = rewrite-loop stagnation."))
    story.append(sp(10))

    # ── 3. THE FOUR GUARDRAILS ────────────────────────────────────────────────
    story.append(h1("3. The Four Guardrails — Design Detail"))
    story.append(hr())

    # 3.1 Goal Drift
    guardrail_cards = [
        (
            "3.1  Goal Drift Detection",
            AMBER, AMBER_LIGHT,
            "What it is: The agent wanders away from the brand's content objective — "
            "triggered by adversarial website content, an overly creative writer node, "
            "or LLM hallucination during rewrite.",
            [
                ("<b>Level 1 — Hash fingerprint</b> (fast, zero LLM cost): After "
                 "<code>extract_node</code> compute "
                 "<code>goal_fingerprint = hash(url_domain + brand_name + niche)</code>. "
                 "After <code>write_node</code> verify the article title / primary keyword "
                 "still matches the brand domain. If not → <code>abort_reason = "
                 "'goal_drift'</code> → route to END.",
                 None),
                ("<b>Level 2 — LLM sanity call</b> (recommended): A lightweight "
                 "structured-output call after <code>write_node</code>: "
                 "\"Does this article serve [brand_name]'s content goals? YES/NO + reason.\" "
                 "If NO → inject correction feedback and force one rewrite attempt; "
                 "if still NO → abort.",
                 None),
                ("<b>Level 3 — Embedding cosine similarity</b> (production): Embed "
                 "the extractor output and the article at inference time. "
                 "If similarity &lt; 0.75 → drift detected. "
                 "Requires an embedding API call but is robust against subtle drift.",
                 None),
            ],
            ["AgentState keys added: <code>goal_fingerprint: str</code>, "
             "<code>abort_reason: str</code>"],
        ),
        (
            "3.2  Tool-Use Sequence Enforcement",
            RED, RED_LIGHT,
            "What it is: A node runs with missing upstream state — e.g., the writer "
            "executes before extraction, producing garbage output silently.",
            [
                ("<b>Structural enforcement</b> (already in place): LangGraph's "
                 "<code>StateGraph</code> DAG topology enforces execution order. "
                 "Nodes can only be reached via declared edges — this is the primary "
                 "defence and requires no additional code.",
                 None),
                ("<b>Defensive runtime assertions</b> (add to every node): A shared "
                 "<code>_require_keys(state, keys, caller)</code> helper raises "
                 "<code>ValueError</code> immediately if any upstream key is "
                 "<code>None</code>. This catches any future graph topology bugs "
                 "at the earliest possible point.",
                 "def _require_keys(state, keys, caller):\n"
                 "    missing = [k for k in keys if not state.get(k)]\n"
                 "    if missing:\n"
                 "        raise ValueError(\n"
                 "            f'[{caller}] Missing: {missing}'\n"
                 "        )"),
                ("<b>LangGraph recursion limit</b>: Set "
                 "<code>recursion_limit=12</code> in <code>ainvoke(config=...)</code>. "
                 "LangGraph raises <code>GraphRecursionError</code> if the graph "
                 "executes more than N steps — hard cap against infinite loops "
                 "caused by edge misconfiguration.",
                 "await agent_graph.ainvoke(\n"
                 "    initial_state,\n"
                 "    config={'recursion_limit': 12}\n"
                 ")"),
            ],
            ["AgentState keys added: none (defensive only)"],
        ),
        (
            "3.3  Loop Detection",
            ORANGE, ORANGE_LIGHT,
            "What it is: The write → score → rewrite loop gets stuck — score doesn't "
            "improve, the same quality issues recur, and the agent wastes tokens "
            "cycling without progress.",
            [
                ("<b>Hard limit</b> (already exists): <code>MAX_REWRITE_ATTEMPTS</code> "
                 "env var (default: 2). Kept as-is — last-resort backstop.",
                 None),
                ("<b>Stagnation detection</b>: Track "
                 "<code>score_history: List[int]</code> in AgentState. "
                 "In <code>_should_rewrite</code>: if the last two scores are "
                 "non-increasing → route to <code>done</code> immediately. "
                 "Prevents wasting a full rewrite when the writer is clearly stuck.",
                 "if (len(score_history) >= 2 and\n"
                 "    score_history[-1] <= score_history[-2]):\n"
                 "    return 'done'  # no improvement, stop"),
                ("<b>Issue-hash detection</b>: Hash the sorted quality issues list "
                 "each scoring round. Track <code>issues_hash_history: List[str]</code>. "
                 "If the same hash appears twice → the writer cannot resolve "
                 "these issues → abort the loop.",
                 "current = md5(str(sorted(issues)).encode()).hexdigest()\n"
                 "if current in issues_hash_history:\n"
                 "    return 'done'  # cycling on same issues"),
            ],
            ["AgentState keys added: <code>score_history: List[int]</code>, "
             "<code>issues_hash_history: List[str]</code>"],
        ),
        (
            "3.4  Token Budget",
            BLUE, BLUE_LIGHT,
            "What it is: A single agent run spanning 5–7 LLM calls (extract, architect, "
            "select, write × up to 3) can consume unbounded tokens, driving up cost "
            "unpredictably.",
            [
                ("<b>Model-agnostic budget in AgentState</b>: Add "
                 "<code>token_budget: int</code> (configured via env var, e.g. 80 000) "
                 "and <code>tokens_used: int</code>. After each LLM call read "
                 "<code>response.response_metadata['usage']</code> — LangChain exposes "
                 "this on OpenAI, Gemini, and Anthropic models. Accumulate into "
                 "<code>tokens_used</code>.",
                 "meta = response.response_metadata.get('usage', {})\n"
                 "tokens = meta.get('total_tokens', 0)\n"
                 "new_used = state['tokens_used'] + tokens\n"
                 "if new_used > state['token_budget']:\n"
                 "    raise TokenBudgetExceededError(new_used)"),
                ("<b>Pre-call prompt estimation</b>: Before each LLM call estimate "
                 "token cost from prompt length (<code>len(prompt) / 4</code> ≈ tokens). "
                 "If estimated remaining budget is insufficient → skip the call and "
                 "route to END with <code>abort_reason = 'token_budget'</code>.",
                 None),
                ("<b>OpenAI callback</b> (OpenAI only, for quick dev): "
                 "<code>get_openai_callback()</code> context manager gives exact "
                 "token counts and cost per call. Useful during development; "
                 "not suitable for multi-provider production use.",
                 None),
            ],
            ["AgentState keys added: <code>token_budget: int</code>, "
             "<code>tokens_used: int</code>"],
        ),
    ]

    for title, accent, bg, what_it_is, points, state_note in guardrail_cards:
        rows = [
            [Paragraph(f"<b>{title}</b>",
                       ParagraphStyle("gh", fontSize=10.5, textColor=accent,
                                      fontName="Helvetica-Bold"))],
            [Paragraph(what_it_is,
                       ParagraphStyle("gw", fontSize=8.5, textColor=GREY_DARK,
                                      fontName="Helvetica-Oblique", leading=12))],
        ]
        for desc, snippet in points:
            rows.append([Paragraph(
                f"• {desc}",
                ParagraphStyle("gp", fontSize=8.5, textColor=GREY_DARK,
                               fontName="Helvetica", leading=12, leftIndent=6))])
            if snippet:
                rows.append([Paragraph(
                    snippet.replace("\n", "<br/>"),
                    ParagraphStyle("gs", fontSize=7.5, textColor=TEAL,
                                   fontName="Courier", leading=11, leftIndent=12,
                                   backColor=colors.HexColor("#f5f5f5")))])
        rows.append([Paragraph(
            f"<i>{state_note[0]}</i>",
            ParagraphStyle("sn", fontSize=8, textColor=accent,
                           fontName="Helvetica-Oblique", leading=11))])

        t = Table(rows, colWidths=[doc.width])
        t.setStyle(TableStyle([
            ("BACKGROUND",    (0,0), (-1,0),  bg),
            ("BACKGROUND",    (0,1), (-1,1),  colors.HexColor("#fafafa")),
            ("ROWBACKGROUNDS",(0,2), (-1,-2), [WHITE, colors.HexColor("#fafafa")]),
            ("BACKGROUND",    (0,-1),(-1,-1), bg),
            ("BOX",           (0,0), (-1,-1), 0.6, accent),
            ("LINEBELOW",     (0,0), (-1,0),  0.4, accent),
            ("TOPPADDING",    (0,0), (-1,-1), 5),
            ("BOTTOMPADDING", (0,0), (-1,-1), 5),
            ("LEFTPADDING",   (0,0), (-1,-1), 8),
            ("RIGHTPADDING",  (0,0), (-1,-1), 8),
        ]))
        story.append(KeepTogether([sp(6), t]))

    story.append(sp(12))

    # ── 4. AGENTSTATE ADDITIONS ───────────────────────────────────────────────
    story.append(h1("4. AgentState — New Keys Required"))
    story.append(hr())
    story.append(sp(4))

    state_rows = [
        ["Key",                    "Type",        "Default", "Guardrail",        "Description"],
        ["goal_fingerprint",       "str",         "''",      "Goal drift",       "hash(domain + brand_name + niche) set by extract_node"],
        ["abort_reason",           "str",         "''",      "All",              "Non-empty string causes /api/agent to return error detail"],
        ["score_history",          "List[int]",   "[]",      "Loop detection",   "Appended after every score_node call"],
        ["issues_hash_history",    "List[str]",   "[]",      "Loop detection",   "MD5 of sorted quality_issues, appended each scoring round"],
        ["token_budget",           "int",         "80000",   "Token budget",     "Configurable via TOKEN_BUDGET env var"],
        ["tokens_used",            "int",         "0",       "Token budget",     "Accumulated from response_metadata['usage'] each LLM call"],
    ]

    col_w2 = [3.5*cm, 2.2*cm, 1.8*cm, 3*cm, doc.width - 10.5*cm]
    t2 = Table(state_rows, colWidths=col_w2)
    t2.setStyle(TableStyle([
        ("BACKGROUND",     (0,0), (-1,0),  GREY_DARK),
        ("TEXTCOLOR",      (0,0), (-1,0),  WHITE),
        ("FONTNAME",       (0,0), (-1,0),  "Helvetica-Bold"),
        ("FONTSIZE",       (0,0), (-1,-1), 7.5),
        ("FONTNAME",       (0,1), (2,-1),  "Courier"),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, GREY_LIGHT]),
        ("BOX",            (0,0), (-1,-1), 0.5, GREY_MID),
        ("INNERGRID",      (0,0), (-1,-1), 0.3, GREY_MID),
        ("TOPPADDING",     (0,0), (-1,-1), 3),
        ("BOTTOMPADDING",  (0,0), (-1,-1), 3),
        ("LEFTPADDING",    (0,0), (-1,-1), 5),
        ("VALIGN",         (0,0), (-1,-1), "MIDDLE"),
    ]))
    story.append(t2)
    story.append(sp(12))

    # ── 5. NEW FILE: guardrails.py ────────────────────────────────────────────
    story.append(h1("5. New Module: backend/app/graph/guardrails.py"))
    story.append(hr())
    story.append(body(
        "All guardrail logic is consolidated in one module. Nodes call these "
        "helpers rather than implementing checks inline, keeping node code clean "
        "and making guardrails independently testable."
    ))
    story.append(sp(4))

    fn_rows = [
        ["Function",                        "Called by",                  "Returns",         "Purpose"],
        ["_require_keys(state, keys, caller)","every node (entry)",      "raises ValueError","Sequence enforcement — asserts upstream state exists"],
        ["fingerprint_goal(state)",          "extract_node (exit)",       "str (hash)",      "Captures the brand+domain goal as a stable fingerprint"],
        ["check_goal_drift(state, article)", "write_node (exit)",         "'ok'|'drift'",    "Compares article topic against stored goal fingerprint"],
        ["check_loop_stagnation(state)",     "_should_rewrite edge",      "'continue'|'stop'","Score history + issue-hash stagnation detection"],
        ["check_token_budget(state, tokens)","every node (post-LLM call)","'ok'|'exceeded'", "Accumulates usage and compares against budget"],
        ["update_tokens(state, response)",   "every node (post-LLM call)","dict (state patch)","Reads response_metadata and returns token count delta"],
    ]

    col_w3 = [4.5*cm, 3.5*cm, 2.5*cm, doc.width - 10.5*cm]
    t3 = Table(fn_rows, colWidths=col_w3)
    t3.setStyle(TableStyle([
        ("BACKGROUND",     (0,0), (-1,0),  TEAL),
        ("TEXTCOLOR",      (0,0), (-1,0),  WHITE),
        ("FONTNAME",       (0,0), (-1,0),  "Helvetica-Bold"),
        ("FONTSIZE",       (0,0), (-1,-1), 7.5),
        ("FONTNAME",       (0,1), (1,-1),  "Courier"),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, TEAL_LIGHT]),
        ("BOX",            (0,0), (-1,-1), 0.5, TEAL),
        ("INNERGRID",      (0,0), (-1,-1), 0.3, GREY_MID),
        ("TOPPADDING",     (0,0), (-1,-1), 4),
        ("BOTTOMPADDING",  (0,0), (-1,-1), 4),
        ("LEFTPADDING",    (0,0), (-1,-1), 5),
        ("VALIGN",         (0,0), (-1,-1), "MIDDLE"),
    ]))
    story.append(t3)
    story.append(sp(12))

    # ── 6. IMPLEMENTATION PHASES ──────────────────────────────────────────────
    story.append(h1("6. Implementation Phases"))
    story.append(hr())
    story.append(sp(4))
    story.append(build_phases_diagram())
    story.append(cap("Figure 3 — Three implementation phases, ordered by impact-per-effort."))
    story.append(sp(8))

    phases_detail = [
        (
            "Phase 1 — Inline Guardrails (~1 day)", BLUE, BLUE_LIGHT,
            [
                "Add 6 new keys to <code>AgentState</code> (goal_fingerprint, abort_reason, "
                "score_history, issues_hash_history, token_budget, tokens_used).",
                "Create <code>backend/app/graph/guardrails.py</code> with the six helper "
                "functions described in §5.",
                "Update all five <code>agent_nodes.py</code> functions to call "
                "<code>_require_keys()</code> on entry and <code>update_tokens()</code> "
                "after each LLM call.",
                "Update <code>_should_rewrite</code> in <code>agent_graph.py</code> to call "
                "<code>check_loop_stagnation()</code> before the existing retry counter check.",
                "Set <code>recursion_limit=12</code> in <code>agent_graph.ainvoke()</code>.",
                "Surface <code>abort_reason</code> and <code>tokens_used</code> in "
                "<code>AgentResponse</code> and display them in the frontend dialog.",
                "Add <code>TOKEN_BUDGET</code> env var (default 80 000) to "
                "<code>core/config.py</code>.",
            ]
        ),
        (
            "Phase 2 — LangSmith Observability (~30 min)", PURPLE, PURPLE_LIGHT,
            [
                "Create a LangSmith account and project named <code>brand2blog</code>.",
                "Add three env vars to <code>.env</code>: "
                "<code>LANGCHAIN_TRACING_V2=true</code>, "
                "<code>LANGCHAIN_API_KEY=&lt;key&gt;</code>, "
                "<code>LANGCHAIN_PROJECT=brand2blog</code>.",
                "Zero code changes required — LangGraph instruments every node automatically, "
                "emitting a span per node with full input/output state, token counts, "
                "latency, and LLM prompts/completions.",
                "Every <code>POST /api/agent</code> call produces one <b>Trace</b> in the "
                "LangSmith UI. Quality-loop iterations appear as repeated "
                "<code>write</code> + <code>score</code> spans within that trace.",
                "Use the Trace view to diagnose goal drift (read the write_node output), "
                "stagnation (compare score spans), and token waste (aggregated usage panel).",
            ]
        ),
        (
            "Phase 3 — OpenTelemetry (2–3 days, when scaling)", TEAL, TEAL_LIGHT,
            [
                "Install <code>opentelemetry-sdk</code>, <code>opentelemetry-exporter-otlp</code>, "
                "and <b>OpenLLMetry</b> (by Traceloop) — the latter auto-instruments LangChain "
                "calls with OTel spans, eliminating per-call boilerplate.",
                "Wrap each node body in <code>tracer.start_as_current_span(node_name)</code>. "
                "Set span attributes for key state fields (url, brand_name, quality_score, "
                "tokens_used, abort_reason).",
                "Configure an OTel collector (Jaeger for local dev; Honeycomb, Datadog, or "
                "Grafana Tempo for production). Export the backend's <code>OTEL_EXPORTER_OTLP_ENDPOINT</code>.",
                "Each <code>POST /api/agent</code> call becomes one <b>Trace</b>; "
                "each node execution becomes a child <b>Span</b>. Span attributes are "
                "queryable — e.g., 'show all traces where abort_reason = goal_drift'.",
                "Set up alerting rules: token_budget_exceeded, quality_score &lt; 50 "
                "after max rewrites, agent runtime &gt; 180 s.",
            ]
        ),
    ]

    for title, accent, bg, points in phases_detail:
        rows = [[Paragraph(f"<b>{title}</b>",
                           ParagraphStyle("ph", fontSize=10, textColor=accent,
                                          fontName="Helvetica-Bold"))]]
        for pt in points:
            rows.append([Paragraph(
                f"• {pt}",
                ParagraphStyle("pp", fontSize=8.5, textColor=GREY_DARK,
                               fontName="Helvetica", leading=12, leftIndent=6))])

        t = Table(rows, colWidths=[doc.width])
        t.setStyle(TableStyle([
            ("BACKGROUND",    (0,0), (-1,0),  bg),
            ("ROWBACKGROUNDS",(0,1), (-1,-1), [WHITE, colors.HexColor("#fafafa")]),
            ("BOX",           (0,0), (-1,-1), 0.6, accent),
            ("LINEBELOW",     (0,0), (-1,0),  0.4, accent),
            ("TOPPADDING",    (0,0), (-1,-1), 5),
            ("BOTTOMPADDING", (0,0), (-1,-1), 5),
            ("LEFTPADDING",   (0,0), (-1,-1), 8),
            ("RIGHTPADDING",  (0,0), (-1,-1), 8),
        ]))
        story.append(KeepTogether([sp(6), t]))

    story.append(sp(12))

    # ── 7. CONFIG ADDITIONS ───────────────────────────────────────────────────
    story.append(h1("7. Configuration Additions"))
    story.append(hr())
    story.append(sp(4))

    cfg_rows = [
        ["Env var",                  "Default",  "Phase", "Purpose"],
        ["TOKEN_BUDGET",             "80000",    "1",     "Max tokens per agent run (all LLM calls combined)"],
        ["GOAL_DRIFT_ENABLED",       "true",     "1",     "Toggle goal-drift fingerprint check"],
        ["GOAL_DRIFT_LLM_CHECK",     "false",    "1",     "Enable LLM sanity-call after write_node (extra cost)"],
        ["LOOP_STAGNATION_ENABLED",  "true",     "1",     "Enable score-history + issue-hash stagnation guard"],
        ["LANGCHAIN_TRACING_V2",     "false",    "2",     "Enable LangSmith automatic tracing"],
        ["LANGCHAIN_API_KEY",        "—",        "2",     "LangSmith API key"],
        ["LANGCHAIN_PROJECT",        "brand2blog","2",    "LangSmith project name for grouping traces"],
        ["OTEL_EXPORTER_OTLP_ENDPOINT","—",      "3",     "OpenTelemetry collector endpoint"],
        ["OTEL_SERVICE_NAME",        "brand2blog","3",    "Service name tag on all spans"],
    ]

    col_w4 = [5*cm, 2.5*cm, 1.5*cm, doc.width - 9*cm]
    t4 = Table(cfg_rows, colWidths=col_w4)
    t4.setStyle(TableStyle([
        ("BACKGROUND",     (0,0), (-1,0),  GREY_DARK),
        ("TEXTCOLOR",      (0,0), (-1,0),  WHITE),
        ("FONTNAME",       (0,0), (-1,0),  "Helvetica-Bold"),
        ("FONTSIZE",       (0,0), (-1,-1), 8),
        ("FONTNAME",       (0,1), (1,-1),  "Courier"),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, GREY_LIGHT]),
        ("BOX",            (0,0), (-1,-1), 0.5, GREY_MID),
        ("INNERGRID",      (0,0), (-1,-1), 0.3, GREY_MID),
        ("TOPPADDING",     (0,0), (-1,-1), 4),
        ("BOTTOMPADDING",  (0,0), (-1,-1), 4),
        ("LEFTPADDING",    (0,0), (-1,-1), 6),
        ("VALIGN",         (0,0), (-1,-1), "MIDDLE"),
    ]))
    story.append(t4)
    story.append(sp(12))

    # ── 8. DECISION SUMMARY ───────────────────────────────────────────────────
    story.append(h1("8. Decision Summary"))
    story.append(hr())
    story.append(sp(4))

    dec_rows = [
        ["If you want…",                                    "Use"],
        ["Guardrails in production today",                  "Phase 1 — inline AgentState + guardrails.py"],
        ["Debug agent runs without custom code",            "Phase 2 — LangSmith (env vars only)"],
        ["Vendor-neutral tracing for multiple services",    "Phase 3 — OpenTelemetry + OpenLLMetry"],
        ["Goal drift detection, lightweight",               "Phase 1 hash fingerprint + title check"],
        ["Goal drift detection, robust",                    "Phase 1 LLM sanity call (GOAL_DRIFT_LLM_CHECK=true)"],
        ["Token cost under control immediately",            "Phase 1 TOKEN_BUDGET + usage_metadata"],
        ["Alerting when quality score tanks",               "Phase 3 OTel alert rule"],
        ["See full prompt/completion text for debugging",   "Phase 2 LangSmith trace view"],
    ]

    col_w5 = [8*cm, doc.width - 8*cm]
    t5 = Table(dec_rows, colWidths=col_w5)
    t5.setStyle(TableStyle([
        ("BACKGROUND",     (0,0), (-1,0),  PURPLE),
        ("TEXTCOLOR",      (0,0), (-1,0),  WHITE),
        ("FONTNAME",       (0,0), (-1,0),  "Helvetica-Bold"),
        ("FONTSIZE",       (0,0), (-1,-1), 8.5),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, PURPLE_LIGHT]),
        ("BOX",            (0,0), (-1,-1), 0.5, PURPLE),
        ("INNERGRID",      (0,0), (-1,-1), 0.3, GREY_MID),
        ("TOPPADDING",     (0,0), (-1,-1), 5),
        ("BOTTOMPADDING",  (0,0), (-1,-1), 5),
        ("LEFTPADDING",    (0,0), (-1,-1), 8),
        ("VALIGN",         (0,0), (-1,-1), "MIDDLE"),
    ]))
    story.append(t5)
    story.append(sp(14))

    # ── FOOTER ────────────────────────────────────────────────────────────────
    story.append(HRFlowable(width="100%", thickness=0.4, color=GREY_MID,
                            spaceAfter=4, spaceBefore=4))
    story.append(Paragraph(
        "Brand2Blog · Agentic Guardrails Plan · 2026-06-06",
        S["foot"],
    ))

    doc.build(story)
    print(f"PDF written → {OUTPUT}")


if __name__ == "__main__":
    build_pdf()
