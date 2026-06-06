import streamlit as st
import httpx

st.set_page_config(
    page_title="Brand2Blog",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
.phase-header { font-size: 1.1rem; font-weight: 600; margin-bottom: 0.25rem; }
.idea-tag {
    display: inline-block;
    background: #e8f0fe;
    color: #1a73e8;
    border-radius: 4px;
    padding: 1px 8px;
    font-size: 0.78rem;
    margin-right: 4px;
}
.quality-pass { color: #1e8c4e; font-weight: 600; }
.quality-fail { color: #d93025; font-weight: 600; }
.step-done  { color: #1e8c4e; }
.step-active { color: #1a73e8; font-weight: 600; }
.step-idle  { color: #9aa0a6; }
.agent-badge {
    display: inline-block;
    background: #f0e6ff;
    color: #6a1b9a;
    border-radius: 4px;
    padding: 2px 10px;
    font-size: 0.82rem;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ── Session state defaults ────────────────────────────────────────────────────
_DEFAULTS = {
    "extractor_output": None,
    "architect_output": None,
    "competitor_search_used": False,
    "selected_idea": None,
    "article_result": None,
    "agent_selection_reason": "",
    "agent_run": False,
    "agent_judge_verdict": None,
    "agent_judge_passed": True,
    "agent_drift_indicators": [],
    "agent_execution_trace": [],
    "agent_trajectory_valid": True,
    "agent_loop_cycles": 0,
}
for k, v in _DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Helpers ───────────────────────────────────────────────────────────────────
def reset_from(phase: int):
    if phase <= 1:
        st.session_state.extractor_output = None
    if phase <= 2:
        st.session_state.architect_output = None
        st.session_state.competitor_search_used = False
    if phase <= 3:
        st.session_state.selected_idea = None
        st.session_state.article_result = None
    st.session_state.agent_selection_reason = ""
    st.session_state.agent_run = False
    st.session_state.agent_judge_verdict = None
    st.session_state.agent_judge_passed = True
    st.session_state.agent_drift_indicators = []
    st.session_state.agent_execution_trace = []
    st.session_state.agent_trajectory_valid = True
    st.session_state.agent_loop_cycles = 0


def post(backend_url: str, path: str, payload: dict, timeout: int = 180) -> dict:
    r = httpx.post(f"{backend_url}{path}", json=payload, timeout=timeout)
    r.raise_for_status()
    return r.json()


def phase_label(index: int, current: int, label: str) -> str:
    if index < current:
        return f'<span class="step-done">✓ {label}</span>'
    if index == current:
        return f'<span class="step-active">▶ {label}</span>'
    return f'<span class="step-idle">○ {label}</span>'


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ✍️ Brand2Blog")
    st.caption("URL → Brand → Ideas → Article")
    st.divider()

    backend_url = st.text_input("Backend URL", value="http://localhost:8000")

    try:
        h = httpx.get(f"{backend_url}/api/health", timeout=4).json()
        st.success(f"Backend ready · {h['default_provider']}/{h['default_model']}")
        if h.get("tavily_enabled"):
            st.info("🔍 Competitor search enabled (Tavily)")
        st.caption(
            f"Quality threshold: **{h.get('quality_threshold', 70)}** · "
            f"Max rewrites: **{h.get('max_rewrite_attempts', 2)}**"
        )
    except Exception:
        st.error("Backend not reachable — start it first")

    st.divider()

    llm_mode = st.radio(
        "LLM Provider",
        ["app_default", "gemini_user", "openai_user"],
        format_func=lambda x: {
            "app_default": "App Default",
            "gemini_user": "Gemini (my key)",
            "openai_user": "OpenAI (my key)",
        }[x],
    )
    api_key = None
    if llm_mode != "app_default":
        api_key = st.text_input("API Key", type="password", placeholder="Paste your key")

    st.divider()
    if st.button("🔄 Start Over", use_container_width=True):
        reset_from(1)
        st.rerun()


# ── Auto Mode Dialog ──────────────────────────────────────────────────────────
@st.dialog("⚡ Auto Mode — One URL, One Perfect Blog", width="large")
def auto_mode_dialog():
    st.markdown(
        "The agent handles **everything** — no choices needed. "
        "Just paste a URL and it extracts brand intelligence, generates 10 ideas, "
        "picks the most timely & impactful one, writes the article, and quality-checks it."
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.markdown("**1** Extract brand")
    c2.markdown("**2** Generate 10 ideas")
    c3.markdown("**3** Pick best for *right now*")
    c4.markdown("**4** Write & quality-check")

    st.divider()

    auto_url = st.text_input(
        "Brand URL",
        placeholder="https://yourbrand.com",
        key="auto_url_input",
    )

    auto_llm = st.radio(
        "LLM Provider",
        ["app_default", "gemini_user", "openai_user"],
        format_func=lambda x: {
            "app_default": "App Default",
            "gemini_user": "Gemini (my key)",
            "openai_user": "OpenAI (my key)",
        }[x],
        key="auto_llm_mode",
        horizontal=True,
    )

    auto_key = None
    if auto_llm != "app_default":
        auto_key = st.text_input(
            "API Key", type="password", placeholder="Paste your key", key="auto_api_key"
        )

    st.divider()

    col_btn, col_note = st.columns([1, 2])
    run_clicked = col_btn.button(
        "🚀 Run Agent",
        type="primary",
        disabled=not auto_url,
        use_container_width=True,
    )
    col_note.caption(
        "Takes 60–120 s — the agent thinks deeply across all four stages"
    )

    if run_clicked and auto_url:
        reset_from(1)
        with st.spinner(
            "Agent running: Extract → 10 Ideas → Pick Best for Today → Write → Quality Check…"
        ):
            try:
                data = post(
                    backend_url,
                    "/api/agent",
                    {
                        "url": auto_url,
                        "llm_mode": auto_llm,
                        "api_key": auto_key,
                    },
                    timeout=600,
                )
                if data["status"] == "success":
                    # Populate all session state as if user went through the manual flow
                    st.session_state.extractor_output = data["extractor_output"]
                    st.session_state.architect_output = data["architect_output"]
                    st.session_state.competitor_search_used = False
                    st.session_state.selected_idea = data["selected_idea"]
                    st.session_state.article_result = {
                        "status": "success",
                        "data": data["article"],
                        "quality_score": data["quality_score"],
                        "rewrite_count": data["rewrite_count"],
                        "quality_issues": data["quality_issues"],
                    }
                    st.session_state.agent_selection_reason = data.get("selection_reason", "")
                    st.session_state.agent_judge_verdict = data.get("judge_verdict")
                    st.session_state.agent_judge_passed = data.get("judge_passed", True)
                    st.session_state.agent_drift_indicators = data.get("drift_indicators", [])
                    st.session_state.agent_execution_trace = data.get("execution_trace", [])
                    st.session_state.agent_trajectory_valid = data.get("trajectory_valid", True)
                    st.session_state.agent_loop_cycles = data.get("loop_cycles", 0)
                    st.session_state.agent_run = True
                    st.rerun()
                else:
                    st.error(f"Agent failed: {data.get('error')}")
            except httpx.HTTPStatusError as e:
                if e.response.status_code == 422:
                    try:
                        detail = e.response.json().get("detail", {})
                    except Exception:
                        detail = {}
                    if isinstance(detail, dict) and detail.get("error") == "trajectory_violation":
                        st.error("🛡️ **Trajectory guardrail fired — article blocked**")
                        st.write(f"**Execution trace:** `{'` → `'.join(detail.get('execution_trace', []))}`")
                        for v in detail.get("violations", []):
                            st.warning(f"**{v['rule']}**: {v['detail']}")
                    else:
                        st.error(f"HTTP 422: {e.response.text}")
                else:
                    st.error(f"HTTP {e.response.status_code}: {e.response.text}")
            except Exception as e:
                st.error(str(e))


# ── Header ────────────────────────────────────────────────────────────────────
col_title, col_auto = st.columns([5, 1])
with col_title:
    st.markdown("# Brand2Blog")
    st.caption("Transform any brand URL into a fully scored, SEO-optimised blog article.")
with col_auto:
    st.write("")  # vertical alignment nudge
    if st.button("⚡ Auto Mode", type="secondary", use_container_width=True,
                 help="URL → Brand → Best Idea → Article — fully autonomous"):
        auto_mode_dialog()

# ── Progress steps ────────────────────────────────────────────────────────────
current_phase = (
    3 if st.session_state.article_result
    else 2 if st.session_state.selected_idea
    else 1 if st.session_state.extractor_output
    else 0
)

steps = ["Extract Brand", "Generate Ideas", "Write Article"]
cols = st.columns(3)
for i, (col, step) in enumerate(zip(cols, steps)):
    col.markdown(phase_label(i, current_phase, step), unsafe_allow_html=True)

st.divider()


# ═══════════════════════════════════════════════════════════════════════════════
# PHASE 1 — EXTRACT
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('<p class="phase-header">Phase 1 — Extract Brand Intelligence</p>', unsafe_allow_html=True)

col_url, col_btn = st.columns([4, 1])
url_input = col_url.text_input("Brand URL", placeholder="https://yourbrand.com", label_visibility="collapsed")
extract_clicked = col_btn.button("Extract →", type="primary", use_container_width=True, disabled=not url_input)

if extract_clicked:
    reset_from(1)
    with st.spinner("Fetching website and analysing brand…"):
        try:
            data = post(backend_url, "/api/extract", {
                "url": url_input,
                "llm_mode": llm_mode,
                "api_key": api_key,
            })
            if data["status"] == "success":
                st.session_state.extractor_output = data["data"]
                st.rerun()
            else:
                st.error(f"Extraction failed: {data.get('error')}")
        except httpx.HTTPStatusError as e:
            st.error(f"HTTP {e.response.status_code}: {e.response.text}")
        except Exception as e:
            st.error(str(e))

if st.session_state.extractor_output:
    ed = st.session_state.extractor_output

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Brand", ed.get("brand_name", "—"))
    m2.metric("Niche", (ed.get("niche") or "—")[:28])
    m3.metric("Keywords found", len(ed.get("keyword_suggestions", [])))
    m4.metric("SEO opportunities", len(ed.get("seo_opportunities", [])))

    t_overview, t_kw, t_blog = st.tabs(["Brand Overview", "Keywords & SEO", "Blog Intelligence"])

    with t_overview:
        st.write(f"**Summary:** {ed.get('company_summary', '')}")
        st.write(f"**Value proposition:** {ed.get('value_proposition', '')}")
        st.write(f"**Brand voice:** {ed.get('brand_voice', '')}")
        c1, c2, c3 = st.columns(3)
        with c1:
            st.write("**Differentiators**")
            for d in ed.get("differentiators", []):
                st.write(f"• {d}")
        with c2:
            st.write("**Trust signals**")
            for t in ed.get("trust_signals", []):
                st.write(f"• {t}")
        with c3:
            st.write("**Audience**")
            for a in ed.get("audience", []):
                st.write(f"• {a}")

    with t_kw:
        kws = ed.get("keyword_suggestions", [])
        c1, c2 = st.columns(2)
        for i, kw in enumerate(kws):
            (c1 if i % 2 == 0 else c2).markdown(f"`{kw}`")
        st.divider()
        st.write("**SEO Opportunities**")
        for opp in ed.get("seo_opportunities", []):
            st.write(f"• {opp}")

    with t_blog:
        summary = ed.get("blog_section_summary")
        if summary:
            st.write(f"**Blog focus:** {summary}")
        examples = ed.get("blog_post_examples", [])
        if examples:
            st.write("**Post examples:**")
            for ex in examples:
                st.write(f"• {ex}")
        themes = ed.get("content_themes", [])
        if themes:
            st.write("**Content themes:** " + " · ".join(f"`{t}`" for t in themes))

    st.divider()


# ═══════════════════════════════════════════════════════════════════════════════
# PHASE 2 — ARCHITECT
# ═══════════════════════════════════════════════════════════════════════════════
if st.session_state.extractor_output:
    st.markdown('<p class="phase-header">Phase 2 — Generate Blog Ideas</p>', unsafe_allow_html=True)

    if st.session_state.agent_run:
        st.markdown(
            '<span class="agent-badge">⚡ Auto Mode — 10 ideas generated by agent</span>',
            unsafe_allow_html=True,
        )
        st.write("")

    kw_input = st.text_input(
        "Additional keywords (optional)",
        placeholder="e.g. soy candles, reading nook, self-care gifts",
        label_visibility="visible",
    )
    user_keywords = [k.strip() for k in kw_input.split(",") if k.strip()]

    if not st.session_state.agent_run:
        if st.button("Generate 10 Blog Ideas →", type="primary"):
            reset_from(2)
            with st.spinner("Searching competitors and generating ideas…"):
                try:
                    data = post(backend_url, "/api/architect", {
                        "extractor_output": st.session_state.extractor_output,
                        "user_keywords": user_keywords,
                        "llm_mode": llm_mode,
                        "api_key": api_key,
                    })
                    if data["status"] == "success":
                        st.session_state.architect_output = data["data"]
                        st.session_state.competitor_search_used = data.get("competitor_search_used", False)
                        st.rerun()
                    else:
                        st.error(f"Failed: {data.get('error')}")
                except Exception as e:
                    st.error(str(e))

    if st.session_state.architect_output:
        ao = st.session_state.architect_output

        if st.session_state.competitor_search_used:
            st.info("🔍 Live competitor web search was used to shape these ideas")

        st.write(f"**Strategy:** {ao.get('content_strategy_notes', '')}")

        if st.session_state.agent_run:
            selected_id = (st.session_state.selected_idea or {}).get("id", "")
            st.write(
                "**Ideas generated — agent auto-selected the best one. "
                "You can expand any idea or pick a different one to write:**"
            )
        else:
            selected_id = ""
            st.write("**Click an idea to expand it, then select it to write:**")

        ideas = ao.get("blog_ideas", [])
        for idea in ideas:
            funnel = idea.get("funnel_stage", "")
            intent = idea.get("search_intent", "")
            is_agent_pick = st.session_state.agent_run and idea.get("id") == selected_id
            tag_html = (
                f'<span class="idea-tag">{funnel}</span>'
                f'<span class="idea-tag">{intent}</span>'
            )
            if is_agent_pick:
                tag_html += ' <span class="agent-badge">⚡ Agent pick</span>'

            with st.expander(idea["title"], expanded=is_agent_pick):
                st.markdown(tag_html, unsafe_allow_html=True)

                if is_agent_pick and st.session_state.agent_selection_reason:
                    st.info(f"**Why agent picked this:** {st.session_state.agent_selection_reason}")

                c1, c2 = st.columns(2)
                with c1:
                    st.write(f"**Primary keyword:** `{idea.get('primary_keyword', '')}`")
                    st.write(f"**Secondary keywords:** {', '.join(f'`{k}`' for k in idea.get('secondary_keywords', []))}")
                    st.write(f"**Target audience:** {idea.get('target_audience', '')}")
                    st.write(f"**Angle:** {idea.get('angle', '')}")
                with c2:
                    st.write(f"**Why it can rank:** {idea.get('why_it_can_rank', '')}")
                    st.write("**Outline:**")
                    for h in idea.get("outline", []):
                        st.write(f"  • {h}")
                    st.write(f"**CTA direction:** {idea.get('suggested_cta', '')}")

                if not (is_agent_pick and st.session_state.article_result):
                    if st.button("Write this article →", key=f"sel_{idea['id']}", type="primary"):
                        st.session_state.selected_idea = idea
                        st.session_state.article_result = None
                        st.session_state.agent_run = False
                        st.session_state.agent_selection_reason = ""
                        st.rerun()

        st.divider()


# ═══════════════════════════════════════════════════════════════════════════════
# PHASE 3 — WRITE
# ═══════════════════════════════════════════════════════════════════════════════
if st.session_state.selected_idea:
    idea = st.session_state.selected_idea
    st.markdown('<p class="phase-header">Phase 3 — Write Article</p>', unsafe_allow_html=True)

    if st.session_state.agent_run:
        st.markdown(
            '<span class="agent-badge">⚡ Auto Mode — article written by agent</span>',
            unsafe_allow_html=True,
        )
        st.write("")

    st.info(f"Writing: **{idea['title']}** · `{idea.get('primary_keyword', '')}`")

    if not st.session_state.article_result:
        if st.button("Write Article →", type="primary"):
            with st.spinner(
                "Writing article… LangGraph quality loop will auto-rewrite if score < 70"
            ):
                try:
                    data = post(
                        backend_url,
                        "/api/write",
                        {
                            "extractor_output": st.session_state.extractor_output,
                            "selected_idea": idea,
                            "llm_mode": llm_mode,
                            "api_key": api_key,
                        },
                        timeout=300,
                    )
                    if data["status"] == "success":
                        st.session_state.article_result = data
                        st.rerun()
                    else:
                        st.error(f"Writer failed: {data.get('error')}")
                except Exception as e:
                    st.error(str(e))

    if st.session_state.article_result:
        result = st.session_state.article_result
        article = result["data"]
        score = result.get("quality_score", 0)
        rewrites = result.get("rewrite_count", 0)
        issues = result.get("quality_issues", [])

        m1, m2, m3, m4 = st.columns(4)
        score_delta = "✓ passed" if score >= 70 else "below threshold"
        m1.metric("Quality Score", f"{score} / 100", delta=score_delta)
        m2.metric("Rewrites triggered", rewrites)
        m3.metric("Provider", article.get("provider_used", "—"))
        m4.metric("Model", article.get("model_used", "—"))

        st.progress(score / 100, text=f"SEO/AEO quality: {score}%")

        if issues:
            with st.expander(f"⚠️ {len(issues)} remaining quality issue(s)"):
                for issue in issues:
                    st.write(f"• {issue}")

        st.divider()

        t_article, t_seo, t_faq, t_assets, t_guard = st.tabs([
            "📄 Article", "🔍 SEO Details", "❓ FAQ", "🖼️ Assets & Schema", "🛡️ Guardrails"
        ])

        with t_article:
            markdown_content = article.get("markdown", "")
            st.markdown(markdown_content)
            st.download_button(
                label="⬇️ Download Markdown",
                data=markdown_content,
                file_name=f"{article.get('slug', 'article')}.md",
                mime="text/markdown",
                use_container_width=True,
            )

        with t_seo:
            c1, c2 = st.columns(2)
            with c1:
                meta_title = article.get("meta_title", "")
                st.write(f"**Meta Title** ({len(meta_title)} / 60 chars)")
                st.code(meta_title)

                meta_desc = article.get("meta_description", "")
                st.write(f"**Meta Description** ({len(meta_desc)} / 160 chars)")
                st.code(meta_desc)

                st.write("**Slug**")
                st.code(article.get("slug", ""))

            with c2:
                st.write(f"**Primary Keyword:** `{article.get('primary_keyword', '')}`")
                st.write("**Secondary Keywords:**")
                for kw in article.get("secondary_keywords", []):
                    st.write(f"  `{kw}`")
                st.divider()
                st.write("**Internal Link Suggestions:**")
                for link in article.get("internal_link_suggestions", []):
                    st.write(f"• {link}")
                st.write("**External References:**")
                for ref in article.get("external_reference_suggestions", []):
                    st.write(f"• {ref}")

        with t_faq:
            faq_items = article.get("faq", [])
            if faq_items:
                for item in faq_items:
                    with st.expander(f"Q: {item.get('question', '')}"):
                        st.write(item.get("answer", ""))
            else:
                st.write("No FAQ items returned.")

        with t_assets:
            st.write("**Image Prompts:**")
            for prompt in article.get("image_prompt_suggestions", []):
                st.info(prompt)

            st.write("**Schema Markup Suggestions:**")
            for schema in article.get("schema_suggestions", []):
                st.write(f"• {schema}")

        with t_guard:
            is_agent = st.session_state.agent_run

            if not is_agent:
                st.info(
                    "🛡️ Guardrails only run in **Auto Mode**. "
                    "Use ⚡ Auto Mode to get trajectory enforcement and goal-drift evaluation."
                )
            else:
                # ── Section 1: Trajectory guardrail ───────────────────────
                st.markdown("#### 🛡️ Trajectory Guardrail")
                st.caption(
                    "Verifies every mandatory node ran in the correct order and left "
                    "its expected state keys populated. A violation would have blocked "
                    "this response with HTTP 422 — the article you see passed."
                )

                trace = st.session_state.agent_execution_trace
                loop_cycles = st.session_state.agent_loop_cycles

                if trace:
                    # Colour-coded trace pills
                    NODE_COLOURS = {
                        "extract":     "#1a73e8",
                        "architect":   "#00695c",
                        "select_best": "#6a1b9a",
                        "write":       "#e65100",
                        "judge":       "#ad1457",
                        "score":       "#1e8c4e",
                    }
                    pills = " → ".join(
                        f'<span style="background:{NODE_COLOURS.get(n,"#607d8b")};'
                        f'color:white;padding:2px 9px;border-radius:4px;'
                        f'font-size:0.78rem;font-weight:600">{n}</span>'
                        for n in trace
                    )
                    st.markdown(pills, unsafe_allow_html=True)
                    st.caption(
                        f"{len(trace)} node executions · "
                        f"{loop_cycles} write→judge→score cycle(s)"
                    )

                st.success("✓ Trajectory valid — all nodes ran in expected order with complete state")
                st.divider()

                # ── Section 2: LLM-as-a-judge (goal drift) ────────────────
                st.markdown("#### 🧑‍⚖️ LLM-as-a-Judge — Goal Drift Evaluation")
                st.caption(
                    "A separate LLM call after every write pass evaluates brand alignment "
                    "on four dimensions. Drift triggers a rewrite with correction feedback."
                )

                verdict = st.session_state.get("agent_judge_verdict")
                if verdict:
                    passed = st.session_state.agent_judge_passed
                    overall = verdict.get("overall_score", 0)
                    dims = verdict.get("dimensions", {})
                    indicators = st.session_state.agent_drift_indicators

                    if passed:
                        st.success(f"**ALIGNED** — overall alignment score {overall} / 100")
                    else:
                        st.error(f"**GOAL DRIFT DETECTED** — overall score {overall} / 100")

                    st.progress(overall / 100, text=f"Overall alignment: {overall}%")
                    st.write("")

                    st.write("**Alignment by dimension** (≥ 70 passes):")
                    d1, d2, d3, d4 = st.columns(4)
                    dim_map = [
                        (d1, "Brand Alignment",  "brand_alignment"),
                        (d2, "Topic Relevance",  "topic_relevance"),
                        (d3, "Audience Fit",     "audience_fit"),
                        (d4, "Tone Consistency", "tone_consistency"),
                    ]
                    for col, label, key in dim_map:
                        val = dims.get(key, 0)
                        col.metric(label, f"{val} / 100",
                                   delta="pass" if val >= 70 else "drift",
                                   delta_color="normal" if val >= 70 else "inverse")

                    if indicators:
                        st.divider()
                        st.write(f"**{len(indicators)} drift indicator(s) — fed back to writer on rewrite:**")
                        for ind in indicators:
                            st.warning(f"• {ind}")
                    else:
                        st.divider()
                        st.success("No drift indicators — article is fully aligned with brand goals.")

                    reasoning = verdict.get("reasoning", "")
                    if reasoning:
                        with st.expander("View judge chain-of-thought reasoning"):
                            st.write(reasoning)
