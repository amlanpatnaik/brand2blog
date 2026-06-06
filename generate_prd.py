"""
Generates Brand2Blog Auto Mode PRD as both .docx and .pdf.
Run: /home/ailearn/claude-project/venv/bin/python3 generate_prd.py
"""

import os
from datetime import date

# ── Output paths ───────────────────────────────────────────────────────────────
BASE   = os.path.dirname(__file__)
DOCX   = os.path.join(BASE, "brand2blog_automode_prd.docx")
PDF    = os.path.join(BASE, "brand2blog_automode_prd.pdf")
TODAY  = "2026-06-06"

# ══════════════════════════════════════════════════════════════════════════════
# CONTENT — single source of truth for both formats
# ══════════════════════════════════════════════════════════════════════════════

DOC_CONTROL = [
    ("Document Title",   "Brand2Blog Auto Mode — Product Requirements Document"),
    ("Version",          "1.0"),
    ("Status",           "Approved"),
    ("Date",             TODAY),
    ("Author",           "Brand2Blog Engineering"),
    ("Reviewers",        "Product, Engineering, Security"),
    ("Classification",   "Internal"),
]

REVISION_HISTORY = [
    ["Version", "Date",       "Author",              "Summary"],
    ["0.1",     "2026-05-01", "Engineering",         "Initial draft — pipeline design"],
    ["0.9",     "2026-05-20", "Engineering+Product", "Added guardrails & judge spec"],
    ["1.0",     TODAY,        "Engineering",         "Approved for development"],
]

EXEC_SUMMARY = """\
Brand2Blog Auto Mode is a fully autonomous, LangGraph-powered content-generation \
agent that transforms a single brand URL into a publication-ready, SEO- and \
AEO-optimised blog article with zero human intervention between steps.

A user pastes one URL, selects an LLM provider, and clicks Run Agent. The agent \
extracts complete brand intelligence, generates ten strategically positioned blog \
ideas, selects the single most timely and impactful idea using an LLM judgement \
call, writes a 2,500-3,500-word article, evaluates it for goal drift across four \
semantic dimensions, scores it on an eight-criterion SEO/AEO rubric, and \
self-corrects until a quality threshold of 70/100 is reached — all in 60-120 \
seconds.

A trajectory guardrail enforces the execution sequence as a hard boundary: if any \
mandatory node is skipped, runs out of order, or leaves incomplete state, the \
pipeline returns HTTP 422 and withholds the article entirely.

The product is implemented as a FastAPI backend with a LangGraph StateGraph and a \
Streamlit frontend. It supports three LLM providers (app-default Gemini, \
user-supplied Gemini, user-supplied OpenAI) and is designed for immediate \
deployment on any cloud VM or container platform.\
"""

PRODUCT_GOALS = [
    ("PG-01", "Must Have",    "Reduce time-to-published-draft from hours to under 3 minutes."),
    ("PG-02", "Must Have",    "Guarantee every returned article scores ≥ 70/100 on the SEO/AEO rubric."),
    ("PG-03", "Must Have",    "Enforce pipeline integrity via trajectory guardrail — no partial or out-of-order results."),
    ("PG-04", "Must Have",    "Detect and correct goal drift before the article is returned."),
    ("PG-05", "Should Have",  "Support user-supplied API keys for Gemini and OpenAI."),
    ("PG-06", "Should Have",  "Expose full intermediate outputs (brand intel, all 10 ideas, judge verdict) so users can audit the agent's reasoning."),
    ("PG-07", "Could Have",   "Live competitor search via Tavily to differentiate blog ideas."),
    ("PG-08", "Won't Have",   "Automatic publishing to CMS (out of scope for v1.0)."),
]

SUCCESS_METRICS = [
    ["Metric",                      "Target",         "Measurement Method"],
    ["Article quality score",       "≥ 70 / 100",     "scorer.score_article() on every output"],
    ["Goal drift (judge aligned)",  "≥ 95% of runs",  "judge_passed flag in AgentResponse"],
    ["Trajectory validity",         "100% of runs",   "trajectory_guard.validate_trajectory()"],
    ["End-to-end latency (p95)",    "< 120 s",        "Backend request duration"],
    ["Rewrite rate",                "< 40% of runs",  "rewrite_count > 0 in AgentResponse"],
    ["Token cost per run",          "< $0.15 USD",    "tokens_used × provider rate"],
    ["User-reported satisfaction",  "≥ 4.0 / 5.0",   "In-product feedback widget (v1.1)"],
]

PERSONAS = [
    {
        "id": "P-01",
        "name": "Solo Content Creator",
        "role": "Freelance blogger / small business owner",
        "goal": "Publish 3-4 high-quality SEO articles per week without hiring a writer.",
        "pain": "Writing takes 4-6 hours per article; keyword research is a separate effort.",
        "tech": "Moderate — comfortable with web tools, no coding.",
    },
    {
        "id": "P-02",
        "name": "Digital Marketing Manager",
        "role": "In-house marketer at a mid-size brand",
        "goal": "Scale content output without scaling headcount.",
        "pain": "Agency costs are high; quality is inconsistent; briefs take days to turn around.",
        "tech": "Advanced — manages tools and APIs, evaluates AI outputs critically.",
    },
    {
        "id": "P-03",
        "name": "SEO Agency Analyst",
        "role": "Analyst at a content or SEO agency",
        "goal": "Deliver first-draft articles for 20+ clients per week.",
        "pain": "Each client has a unique brand voice; scaling is the bottleneck.",
        "tech": "Advanced — uses API keys, reviews structured outputs, integrates with CMS.",
    },
]

USER_STORIES = [
    ("US-01", "P-01", "Must Have",
     "As a Solo Content Creator, I want to paste my brand URL and get a complete blog article in under 2 minutes, so that I can publish more without writing everything myself."),
    ("US-02", "P-01", "Must Have",
     "As a Solo Content Creator, I want the agent to choose the most timely topic for today's date automatically, so that I do not need to track seasonality myself."),
    ("US-03", "P-02", "Must Have",
     "As a Digital Marketing Manager, I want to see why the agent picked a specific idea out of 10, so that I can trust or override its reasoning."),
    ("US-04", "P-02", "Must Have",
     "As a Digital Marketing Manager, I want assurance that the article has not drifted away from our brand voice, so that I do not need to manually review every output."),
    ("US-05", "P-02", "Should Have",
     "As a Digital Marketing Manager, I want to supply my own OpenAI or Gemini key, so that my usage is billed to my account and not the platform's."),
    ("US-06", "P-03", "Must Have",
     "As an SEO Agency Analyst, I want the article to include meta title, meta description, slug, FAQ schema, and internal link suggestions, so that CMS publishing is a copy-paste operation."),
    ("US-07", "P-03", "Should Have",
     "As an SEO Agency Analyst, I want to see the full execution trace and quality score breakdown, so that I can audit the pipeline and explain the output to clients."),
    ("US-08", "P-03", "Must Have",
     "As an SEO Agency Analyst, I want a structured JSON response from /api/agent, so that I can automate the workflow in my own toolchain."),
    ("US-09", "All",  "Must Have",
     "As any user, I want the system to never return an article if the pipeline was corrupted or incomplete, so that I never publish garbage output from a broken run."),
    ("US-10", "All",  "Should Have",
     "As any user, I want to download the finished article as a Markdown file, so that I can import it into any CMS."),
]

# ── Functional Requirements ────────────────────────────────────────────────────
FUNCTIONAL_REQS = [
    {
        "id": "FR-01",
        "title": "Brand URL Ingestion & Validation",
        "priority": "Must Have",
        "description": "The system shall accept a single HTTPS URL as the sole user input for Auto Mode, validate it against a security allowlist before any network request is made, and reject disallowed URLs with an HTTP 400 or 403 response.",
        "criteria": [
            "FR-01-AC-01: URL scheme must be http or https; all other schemes return HTTP 400.",
            "FR-01-AC-02: Private IP ranges (10.x, 172.16-31.x, 192.168.x), loopback (127.x, ::1), and link-local addresses return HTTP 403.",
            "FR-01-AC-03: file://, ftp://, and data: URIs return HTTP 400.",
            "FR-01-AC-04: Validation runs before any DNS resolution or HTTP fetch.",
            "FR-01-AC-05: Rejection response includes a machine-readable error code and human-readable message.",
        ],
        "implementation": "backend/app/core/security.py → validate_url()",
    },
    {
        "id": "FR-02",
        "title": "Brand Intelligence Extraction",
        "priority": "Must Have",
        "description": "The extract node shall fetch the brand URL, parse the HTML, truncate content to MAX_CONTENT_CHARS characters, and produce a structured ExtractorOutput containing all fields required by downstream nodes.",
        "criteria": [
            "FR-02-AC-01: HTML is fetched with a configurable timeout (REQUEST_TIMEOUT env var).",
            "FR-02-AC-02: Scripts, styles, nav, footer, and boilerplate elements are stripped before LLM processing.",
            "FR-02-AC-03: Content is truncated to MAX_CONTENT_CHARS (default 15,000) before the LLM call.",
            "FR-02-AC-04: Output contains: brand_name, niche, company_summary, value_proposition, brand_voice, offerings (list), differentiators (list), audience (list), geo_signals (list), trust_signals (list), keyword_suggestions (list ≥5), seo_opportunities (list ≥3), content_themes (list), blog_section_summary, blog_post_examples (list).",
            "FR-02-AC-05: All list fields are non-empty; a failure to populate any mandatory field raises an exception and aborts the pipeline.",
            "FR-02-AC-06: execution_trace receives the stamp 'extract'.",
        ],
        "implementation": "backend/app/chains/extractor_chain.py → run_extractor()\nbackend/app/prompts/extractor_prompt.py",
    },
    {
        "id": "FR-03",
        "title": "Blog Architecture — 10 Idea Generation",
        "priority": "Must Have",
        "description": "The architect node shall generate exactly 10 blog ideas that are optimised for both search engines and AI answer engines, incorporating the current real-world date, upcoming seasonal events, and optionally live competitor research via Tavily.",
        "criteria": [
            "FR-03-AC-01: Output contains exactly 10 BlogIdea objects.",
            "FR-03-AC-02: Each idea contains: id (unique, e.g. 'idea-1'), title, primary_keyword, secondary_keywords (3-4), search_intent (informational|commercial|transactional|navigational), funnel_stage (top|middle|bottom), why_it_can_rank, target_audience, angle, outline (H2 list ≥4 items), suggested_cta.",
            "FR-03-AC-03: At least 3 ideas reference a seasonal event or upcoming occasion within the next 8 weeks of the inference date.",
            "FR-03-AC-04: Ideas span at least 2 distinct funnel stages.",
            "FR-03-AC-05: If TAVILY_API_KEY is set, competitor_search is invoked and search_used flag is true in the response.",
            "FR-03-AC-06: execution_trace receives the stamp 'architect'.",
        ],
        "implementation": "backend/app/chains/architect_chain.py → run_architect()\nbackend/app/prompts/architect_prompt.py\nbackend/app/tools/web_search.py",
    },
    {
        "id": "FR-04",
        "title": "Best Idea Selection (LLM Selector)",
        "priority": "Must Have",
        "description": "The select_best node shall invoke a dedicated LLM structured-output call to evaluate all 10 ideas across four axes and select the single best idea for the current date, returning the idea and a natural-language reason.",
        "criteria": [
            "FR-04-AC-01: Selector evaluates: seasonal/time relevance, ranking feasibility, AEO citation potential, brand authenticity.",
            "FR-04-AC-02: Output is a BestIdeaSelection with selected_id (matching one of the 10 idea IDs) and reason (1-2 sentences).",
            "FR-04-AC-03: If the LLM returns an unrecognised ID, the system falls back to ideas[0] without raising an exception.",
            "FR-04-AC-04: selected_idea and selection_reason are populated in AgentState.",
            "FR-04-AC-05: execution_trace receives the stamp 'select_best'.",
        ],
        "implementation": "backend/app/chains/selector_chain.py → select_best_idea()",
    },
    {
        "id": "FR-05",
        "title": "Article Generation",
        "priority": "Must Have",
        "description": "The write node shall generate a complete, publication-ready blog article as a GeneratedBlog object. On rewrite passes it shall incorporate both SEO/AEO quality feedback and goal-drift correction instructions from the judge node.",
        "criteria": [
            "FR-05-AC-01: Article body (markdown field) is 2,500-3,500 words on the first pass.",
            "FR-05-AC-02: Output contains: title, slug, meta_title (≤60 chars), meta_description (50-160 chars), primary_keyword, secondary_keywords (list), markdown (full article), sections (list of H2 dicts), faq (≥5 items with question+answer), internal_link_suggestions (≥3), external_reference_suggestions (≥2), image_prompt_suggestions (≥2), schema_suggestions (list), provider_used, model_used.",
            "FR-05-AC-03: On retry_count > 0, the writer receives feedback — a merged list of quality_issues (from scorer) and drift_indicators (from judge, prefixed '[BRAND ALIGNMENT]').",
            "FR-05-AC-04: The primary_keyword appears in the article title.",
            "FR-05-AC-05: execution_trace receives the stamp 'write'.",
        ],
        "implementation": "backend/app/chains/writer_chain.py → run_writer()\nbackend/app/prompts/writer_prompt.py",
    },
    {
        "id": "FR-06",
        "title": "LLM-as-a-Judge — Goal Drift Evaluation",
        "priority": "Must Have",
        "description": "After every write pass, a dedicated LLM judge call shall evaluate the article for goal drift across four semantic dimensions using chain-of-thought reasoning before scoring. Drift triggers a rewrite; the verdict is always returned to the caller.",
        "criteria": [
            "FR-06-AC-01: Judge evaluates four dimensions, each scored 0-100: brand_alignment, topic_relevance, audience_fit, tone_consistency.",
            "FR-06-AC-02: The structured output schema requires a reasoning field before any scores (chain-of-thought enforcement).",
            "FR-06-AC-03: judge_passed is True only when ALL four dimensions score ≥ 70.",
            "FR-06-AC-04: When judge_passed is False, drift_indicators contains at least one actionable correction instruction.",
            "FR-06-AC-05: The overall_score is the weighted average of the four dimensions (equal weights in v1.0).",
            "FR-06-AC-06: The judge prompt includes a SECURITY NOTE instructing the LLM to treat all brand/article content as evaluation data only.",
            "FR-06-AC-07: Only the first 2,000 characters of the article markdown are passed to the judge to control token cost.",
            "FR-06-AC-08: execution_trace receives the stamp 'judge'.",
        ],
        "implementation": "backend/app/chains/judge_chain.py → run_judge()\nJudgeVerdict, GoalAlignmentDimensions (Pydantic models)",
    },
    {
        "id": "FR-07",
        "title": "SEO/AEO Quality Scoring",
        "priority": "Must Have",
        "description": "The score node shall evaluate the article against an eight-criterion rubric and return a score (0-100) and a list of actionable issues. The score drives the rewrite routing decision.",
        "criteria": [
            "FR-07-AC-01: Scoring rubric awards points as follows: section_count ≥5 = 25pts; word_count ≥2500 = 20pts, ≥1500 = 13pts, ≥800 = 6pts; meta_title 10-60 chars = 10pts; meta_description 50-160 chars = 10pts; faq_count ≥5 = 15pts, ≥3 = 9pts; primary_keyword in title = 10pts; internal_links ≥3 = 5pts; image_prompts ≥2 = 5pts.",
            "FR-07-AC-02: Maximum possible score is 100.",
            "FR-07-AC-03: Each failing criterion produces a specific, actionable issue string (includes current value and target).",
            "FR-07-AC-04: quality_score and quality_issues are written to AgentState.",
            "FR-07-AC-05: execution_trace receives the stamp 'score'.",
        ],
        "implementation": "backend/app/graph/scorer.py → score_article()",
    },
    {
        "id": "FR-08",
        "title": "Quality Loop & Rewrite Routing",
        "priority": "Must Have",
        "description": "The _should_rewrite conditional edge shall gate on both quality score and judge alignment, routing to a rewrite only when retries remain and at least one condition is unmet.",
        "criteria": [
            "FR-08-AC-01: Routes to 'done' (END) when quality_score ≥ QUALITY_THRESHOLD (default 70) AND judge_passed is True.",
            "FR-08-AC-02: Routes to 'done' when retry_count ≥ MAX_REWRITE_ATTEMPTS (default 2), regardless of score or alignment.",
            "FR-08-AC-03: Routes to 'rewrite' in all other cases.",
            "FR-08-AC-04: On a rewrite, the write node receives the merged feedback (quality_issues + drift_indicators).",
            "FR-08-AC-05: The maximum number of write→judge→score cycles is MAX_REWRITE_ATTEMPTS + 1.",
        ],
        "implementation": "backend/app/graph/agent_graph.py → _should_rewrite()",
    },
    {
        "id": "FR-09",
        "title": "Trajectory Guardrail",
        "priority": "Must Have",
        "description": "After the graph completes, a trajectory guardrail shall validate the execution_trace and state integrity before any response data is returned. A trajectory violation shall result in HTTP 422 and no article data in the body.",
        "criteria": [
            "FR-09-AC-01: execution_trace must begin with ['extract', 'architect', 'select_best'] in exact order.",
            "FR-09-AC-02: The remaining trace must consist of complete write→judge→score cycles (length divisible by 3).",
            "FR-09-AC-03: Each cycle must be exactly ['write', 'judge', 'score'] in order.",
            "FR-09-AC-04: extractor_output must contain brand_name and niche.",
            "FR-09-AC-05: architect_output.blog_ideas must be a non-empty list.",
            "FR-09-AC-06: selected_idea must contain id, title, primary_keyword.",
            "FR-09-AC-07: article must contain markdown and title.",
            "FR-09-AC-08: judge_verdict must contain aligned, overall_score, dimensions.",
            "FR-09-AC-09: quality_score must be ≥ 0.",
            "FR-09-AC-10: On violation, HTTP 422 body contains: error='trajectory_violation', execution_trace (list), violations (list of {rule, detail}).",
            "FR-09-AC-11: On success, execution_trace and loop_cycles are included in the 200 response.",
        ],
        "implementation": "backend/app/graph/trajectory_guard.py → validate_trajectory()\nbackend/app/api/routes/agent.py",
    },
    {
        "id": "FR-10",
        "title": "POST /api/agent Endpoint",
        "priority": "Must Have",
        "description": "The API endpoint shall accept a structured request, execute the full pipeline, apply the trajectory guardrail, and return a comprehensive response including all intermediate outputs.",
        "criteria": [
            "FR-10-AC-01: Request body: {url: str, llm_mode: 'app_default'|'gemini_user'|'openai_user', api_key: str|null}.",
            "FR-10-AC-02: 200 response includes: status, extractor_output, architect_output, selected_idea, article, quality_score, rewrite_count, quality_issues, selection_reason, judge_verdict, judge_passed, drift_indicators, execution_trace, trajectory_valid, loop_cycles.",
            "FR-10-AC-03: 400/403 on URL validation failure.",
            "FR-10-AC-04: 422 on trajectory violation with violation report.",
            "FR-10-AC-05: 500 on unhandled exception (error field in body).",
            "FR-10-AC-06: End-to-end timeout handled by Uvicorn; client timeout should be set to 600 s.",
        ],
        "implementation": "backend/app/api/routes/agent.py",
    },
    {
        "id": "FR-11",
        "title": "Auto Mode Frontend Dialog",
        "priority": "Must Have",
        "description": "The Streamlit frontend shall expose a top-right 'Auto Mode' button that opens a modal dialog for single-URL agent runs. On success the dialog closes and all three pipeline phases render in the main view.",
        "criteria": [
            "FR-11-AC-01: An '⚡ Auto Mode' button is visible in the top-right area of the main content column at all times.",
            "FR-11-AC-02: The dialog contains: URL text input, LLM provider radio (3 options), optional API key field, Run Agent button, estimated time note.",
            "FR-11-AC-03: On success: extractor_output, architect_output, selected_idea, article_result, agent_judge_verdict, execution_trace are stored in session state and st.rerun() closes the dialog.",
            "FR-11-AC-04: The agent-selected idea is auto-expanded with an '⚡ Agent pick' badge and the selection_reason shown inline.",
            "FR-11-AC-05: A '🛡️ Guardrails' tab in the article results shows the execution trace (colour-coded pills) and the LLM-as-a-judge verdict.",
            "FR-11-AC-06: HTTP 422 trajectory violations display a structured error panel listing each violation rule and detail.",
            "FR-11-AC-07: The dialog uses a 600-second httpx timeout for the /api/agent call.",
        ],
        "implementation": "frontend/app.py → auto_mode_dialog(), Guardrails tab",
    },
]

# ── Non-Functional Requirements ────────────────────────────────────────────────
NON_FUNCTIONAL_REQS = [
    {
        "id": "NFR-01", "category": "Performance",
        "requirement": "The full Auto Mode pipeline (URL input to article returned) shall complete within 120 seconds at the 95th percentile under normal load.",
        "metric": "p95 latency < 120 s, measured via backend request duration",
    },
    {
        "id": "NFR-02", "category": "Performance",
        "requirement": "The trajectory guardrail validation shall add no more than 10 ms of overhead to the response path.",
        "metric": "validate_trajectory() wall-clock time < 10 ms (pure Python, no I/O)",
    },
    {
        "id": "NFR-03", "category": "Reliability",
        "requirement": "The quality scoring rubric shall be deterministic — identical input always produces identical output.",
        "metric": "score_article() has zero external calls; output is fully deterministic",
    },
    {
        "id": "NFR-04", "category": "Reliability",
        "requirement": "The trajectory guardrail shall block 100% of pipelines where any mandatory node did not run or left incomplete state.",
        "metric": "100% of synthetic fault-injection tests pass the guardrail check",
    },
    {
        "id": "NFR-05", "category": "Security",
        "requirement": "User-supplied API keys shall never appear in logs, error messages, or response bodies.",
        "metric": "Code audit; no api_key field in any log statement or error serialisation",
    },
    {
        "id": "NFR-06", "category": "Security",
        "requirement": "All scraped brand content shall be treated as data-only input; LLM prompts shall include an explicit instruction-injection guard.",
        "metric": "SECURITY NOTE present in extractor, architect, and judge system prompts",
    },
    {
        "id": "NFR-07", "category": "Security",
        "requirement": "The backend shall enforce CORS with a configurable allowlist; no wildcard origins in production.",
        "metric": "ALLOWED_ORIGINS env var required; default is localhost only",
    },
    {
        "id": "NFR-08", "category": "Cost",
        "requirement": "Average token cost per Auto Mode run shall not exceed $0.15 USD (at Gemini Flash pricing).",
        "metric": "Estimated: extract ~3k tokens + architect ~5k + selector ~2k + write ~8k + judge ~3k + score_0 = ~21k; × up to 3 passes = ~63k tokens max",
    },
    {
        "id": "NFR-09", "category": "Scalability",
        "requirement": "The backend shall handle concurrent Auto Mode requests without shared mutable state between requests.",
        "metric": "AgentState is instantiated fresh per request; no global mutable state in pipeline",
    },
    {
        "id": "NFR-10", "category": "Maintainability",
        "requirement": "All guardrail logic shall be isolated in dedicated modules (trajectory_guard.py, judge_chain.py) and independently unit-testable without running the full graph.",
        "metric": "100% of guardrail functions callable without agent_graph dependency",
    },
    {
        "id": "NFR-11", "category": "Observability",
        "requirement": "The 200 response shall include execution_trace, loop_cycles, quality_score, judge_verdict, and rewrite_count to enable full post-run audit without a separate observability tool.",
        "metric": "All five fields present and non-null in every 200 AgentResponse",
    },
]

# ── LangGraph node specs ───────────────────────────────────────────────────────
NODES = [
    {
        "name": "agent_extract_node",
        "file": "backend/app/graph/agent_nodes.py",
        "chain": "backend/app/chains/extractor_chain.py → run_extractor()",
        "input_keys": ["url", "llm_mode", "api_key"],
        "output_keys": ["extractor_output", "execution_trace += ['extract']"],
        "description": "Fetches the brand URL via httpx, parses HTML with BeautifulSoup4, strips boilerplate, truncates to MAX_CONTENT_CHARS, and invokes the LLM with structured output (ExtractorOutput schema).",
        "error_behaviour": "Exception propagates; LangGraph catches and surfaces as 500 in the route handler.",
    },
    {
        "name": "agent_architect_node",
        "file": "backend/app/graph/agent_nodes.py",
        "chain": "backend/app/chains/architect_chain.py → run_architect()",
        "input_keys": ["extractor_output", "llm_mode", "api_key"],
        "output_keys": ["architect_output", "execution_trace += ['architect']"],
        "description": "Combines brand keywords with optional Tavily competitor search results. Instructs the LLM to reason about today's date and upcoming seasonal events. Generates exactly 10 BlogIdea objects with full metadata.",
        "error_behaviour": "Exception propagates. Tavily failure is non-fatal; search_used flag is False.",
    },
    {
        "name": "agent_select_best_node",
        "file": "backend/app/graph/agent_nodes.py",
        "chain": "backend/app/chains/selector_chain.py → select_best_idea()",
        "input_keys": ["architect_output", "extractor_output", "llm_mode", "api_key"],
        "output_keys": ["selected_idea", "selection_reason", "execution_trace += ['select_best']"],
        "description": "Dedicated LLM structured-output call scoring all 10 ideas on 4 axes: seasonal relevance, ranking feasibility, AEO citation potential, brand authenticity. Returns the winning idea ID and a 1-2 sentence reason. Falls back to ideas[0] on unknown ID.",
        "error_behaviour": "Fallback to ideas[0] on ID mismatch; exception propagates on LLM failure.",
    },
    {
        "name": "agent_write_node",
        "file": "backend/app/graph/agent_nodes.py",
        "chain": "backend/app/chains/writer_chain.py → run_writer()",
        "input_keys": ["extractor_output", "selected_idea", "quality_issues", "drift_indicators", "retry_count", "llm_mode", "api_key"],
        "output_keys": ["article", "retry_count += 1", "execution_trace += ['write']"],
        "description": "Generates a complete GeneratedBlog with markdown body, SEO fields, FAQ, and asset suggestions. On retry_count > 0, merges quality_issues and drift_indicators (prefixed '[BRAND ALIGNMENT]') as explicit correction feedback.",
        "error_behaviour": "Exception propagates. Writer prompt instructs LLM to produce all required fields; missing fields surface as state_integrity violations in the trajectory guard.",
    },
    {
        "name": "agent_judge_node",
        "file": "backend/app/graph/agent_nodes.py",
        "chain": "backend/app/chains/judge_chain.py → run_judge()",
        "input_keys": ["extractor_output", "selected_idea", "article", "llm_mode", "api_key"],
        "output_keys": ["judge_verdict", "judge_passed", "drift_indicators", "execution_trace += ['judge']"],
        "description": "LLM-as-a-judge: evaluates the article's first 2,000 characters against brand profile and content goal on 4 dimensions (0-100 each). Uses chain-of-thought (reasoning field first). Produces JudgeVerdict with drift_indicators when judge_passed is False.",
        "error_behaviour": "Exception propagates. Judge failure leaves judge_passed=True (permissive default) but will likely cause state_integrity violation.",
    },
    {
        "name": "agent_score_node",
        "file": "backend/app/graph/agent_nodes.py",
        "chain": "backend/app/graph/scorer.py → score_article()",
        "input_keys": ["article", "selected_idea"],
        "output_keys": ["quality_score", "quality_issues", "execution_trace += ['score']"],
        "description": "Deterministic, pure-Python scoring against 8 SEO/AEO criteria. No LLM call. Returns a score (0-100) and a list of actionable issue strings for the rewrite feedback loop.",
        "error_behaviour": "Pure Python; exceptions only on malformed article dict (caught upstream as 500).",
    },
]

EDGE_LOGIC = """\
_should_rewrite(state) → 'rewrite' | 'done'

Routing logic (evaluated in order):
  1. if retry_count >= MAX_REWRITE_ATTEMPTS  →  'done'  (hard cap)
  2. if quality_score >= QUALITY_THRESHOLD   \\
     AND judge_passed == True                 →  'done'  (both gates clear)
  3. otherwise                               →  'rewrite'

On 'rewrite': write_node receives merged feedback from quality_issues
and drift_indicators. retry_count increments. judge and score run again.

MAX_REWRITE_ATTEMPTS default: 2  (configurable via env var)
QUALITY_THRESHOLD default: 70    (configurable via env var)
Max write→judge→score cycles: MAX_REWRITE_ATTEMPTS + 1 = 3\
"""

AGENT_STATE_FIELDS = [
    ["Field",              "Type",               "Set by",           "Description"],
    ["url",                "str",                "Request",          "Input brand URL"],
    ["llm_mode",           "str",                "Request",          "'app_default' | 'gemini_user' | 'openai_user'"],
    ["api_key",            "str | None",         "Request",          "User-supplied provider API key"],
    ["extractor_output",   "dict | None",        "extract_node",     "Full ExtractorOutput model dump"],
    ["architect_output",   "dict | None",        "architect_node",   "Full ArchitectOutput (10 ideas + strategy)"],
    ["selected_idea",      "dict | None",        "select_best_node", "Winning BlogIdea dict"],
    ["selection_reason",   "str",                "select_best_node", "LLM explanation of selection"],
    ["article",            "dict | None",        "write_node",       "GeneratedBlog model dump"],
    ["quality_score",      "int",                "score_node",       "0-100 SEO/AEO score"],
    ["quality_issues",     "List[str]",          "score_node",       "Actionable SEO/AEO correction strings"],
    ["retry_count",        "int",                "write_node",       "Increments each write pass (starts 0)"],
    ["judge_verdict",      "dict | None",        "judge_node",       "JudgeVerdict model dump"],
    ["judge_passed",       "bool",               "judge_node",       "True when all 4 dimensions ≥ 70"],
    ["drift_indicators",   "List[str]",          "judge_node",       "Actionable drift corrections for writer"],
    ["execution_trace",    "List[str] (append)", "every node",       "Ordered stamps; operator.add reducer"],
]

TRAJECTORY_RULES = [
    ["Rule",                "Check",                                         "Violation example"],
    ["sequence_order",      "trace[0:3] == ['extract','architect','select_best']", "trace[1] = 'write' (architect skipped)"],
    ["missing_write_cycle", "len(trace) > 3",                                "Graph ended after select_best"],
    ["loop_integrity",      "len(trace[3:]) % 3 == 0",                      "trace[3:] = ['write','judge'] (score missing)"],
    ["loop_sequence",       "Each cycle == ['write','judge','score']",       "Cycle: ['write','score','judge'] (judge/score swapped)"],
    ["state_integrity",     "All 5 output dicts non-null with required keys","article.markdown is None"],
    ["quality_gate",        "quality_score >= 0",                            "quality_score = -1 (score node skipped)"],
]

JUDGE_DIMENSIONS = [
    ["Dimension",          "Score 85-100",                    "Score 70-84",                  "Score <70 (drift)"],
    ["brand_alignment",    "Perfectly reflects brand voice",  "Minor tone deviations",         "Off-brand messaging or values"],
    ["topic_relevance",    "Exactly covers target keyword",   "Slight tangential content",     "Article is about a different topic"],
    ["audience_fit",       "Written for stated audience",     "Slightly broad or narrow",      "Wrong audience entirely"],
    ["tone_consistency",   "Matches brand voice exactly",     "Occasional style mismatches",   "Wrong register or formality level"],
]

SCORING_RUBRIC = [
    ["Criterion",                     "Max pts", "Pass condition",            "Partial credit"],
    ["Section count (H2 headings)",   "25",      "≥ 5 sections",             "n × 5 pts (0-4 sections)"],
    ["Word count",                    "20",      "≥ 2,500 words",            "≥ 1,500 = 13pts; ≥ 800 = 6pts"],
    ["Meta title",                    "10",      "10-60 characters",         "Outside range = 5pts"],
    ["Meta description",              "10",      "50-160 characters",        "Outside range = 5pts"],
    ["FAQ depth",                     "15",      "≥ 5 FAQ items",            "≥ 3 = 9pts"],
    ["Primary keyword in title",      "10",      "Keyword in title (any case)","None"],
    ["Internal link suggestions",     "5",       "≥ 3 suggestions",          "None"],
    ["Image prompt suggestions",      "5",       "≥ 2 prompts",              "None"],
    ["Maximum total",                 "100",     "Pass threshold: 70",       "Max rewrites: 2"],
]

API_REQUEST = """\
POST /api/agent
Content-Type: application/json

{
  "url":      "https://example-brand.com",
  "llm_mode": "app_default",   // "app_default" | "gemini_user" | "openai_user"
  "api_key":  null              // string when llm_mode != "app_default"
}\
"""

API_RESPONSE_200 = """\
HTTP 200 OK

{
  "status":            "success",
  "extractor_output":  { "brand_name": "...", "niche": "...", ... },
  "architect_output":  { "blog_ideas": [...10 ideas...], "content_strategy_notes": "..." },
  "selected_idea":     { "id": "idea-3", "title": "...", "primary_keyword": "...", ... },
  "selection_reason":  "Timely for upcoming summer solstice...",
  "article": {
    "title": "...", "slug": "...", "meta_title": "...", "meta_description": "...",
    "markdown": "# Full article...",
    "sections": [...], "faq": [...], "primary_keyword": "...",
    "secondary_keywords": [...], "internal_link_suggestions": [...],
    "image_prompt_suggestions": [...], "schema_suggestions": [...],
    "provider_used": "gemini", "model_used": "gemini-2.0-flash"
  },
  "quality_score":     84,
  "rewrite_count":     1,
  "quality_issues":    [],
  "judge_verdict":     {
    "reasoning":     "Brand alignment: the article...",
    "aligned":       true,
    "overall_score": 91,
    "dimensions":    { "brand_alignment": 95, "topic_relevance": 88, "audience_fit": 90, "tone_consistency": 91 },
    "drift_indicators": []
  },
  "judge_passed":      true,
  "drift_indicators":  [],
  "execution_trace":   ["extract","architect","select_best","write","judge","score","write","judge","score"],
  "trajectory_valid":  true,
  "loop_cycles":       2
}\
"""

API_RESPONSE_422 = """\
HTTP 422 Unprocessable Entity

{
  "detail": {
    "error":           "trajectory_violation",
    "message":         "Agent did not follow the expected execution sequence...",
    "execution_trace": ["extract", "architect", "write"],
    "violations": [
      { "rule": "sequence_order",  "detail": "Position 2: expected 'select_best', got 'write'" },
      { "rule": "state_integrity", "detail": "'selected_idea' is absent — 'select_best' node may not have run" }
    ]
  }
}\
"""

CONFIG_TABLE = [
    ["Env Var",               "Default",           "Description"],
    ["DEFAULT_PROVIDER",      "gemini",            "LLM backend for app_default mode"],
    ["DEFAULT_MODEL",         "gemini-2.0-flash",  "Model for app_default"],
    ["GEMINI_API_KEY",        "—",                 "Required for app_default with Gemini"],
    ["OPENAI_API_KEY",        "—",                 "Required for app_default with OpenAI"],
    ["GEMINI_USER_MODEL",     "gemini-2.0-flash",  "Model for gemini_user mode"],
    ["OPENAI_USER_MODEL",     "gpt-4o-mini",       "Model for openai_user mode"],
    ["TAVILY_API_KEY",        "—",                 "Enables live competitor search (optional)"],
    ["QUALITY_THRESHOLD",     "70",                "Min score before stopping rewrites"],
    ["MAX_REWRITE_ATTEMPTS",  "2",                 "Max write→judge→score cycles minus 1"],
    ["MAX_CONTENT_CHARS",     "15000",             "HTML truncation limit before LLM call"],
    ["REQUEST_TIMEOUT",       "30",                "HTTP fetch timeout (seconds)"],
    ["LLM_TIMEOUT",           "120",               "Per LLM call timeout (seconds)"],
    ["ALLOWED_ORIGINS",       "http://localhost:3000", "CORS allowlist (comma-separated)"],
]

FILE_MAP = [
    ["Path",                                       "Purpose"],
    ["backend/app/main.py",                        "FastAPI app; registers all routers"],
    ["backend/app/core/config.py",                 "Settings (pydantic-settings, .env)"],
    ["backend/app/core/security.py",               "validate_url() — URL allowlist guardrail"],
    ["backend/app/core/llm.py",                    "get_llm() — LLM provider factory"],
    ["backend/app/schemas/agent.py",               "AgentRequest, AgentResponse"],
    ["backend/app/schemas/extractor.py",           "ExtractorOutput, ExtractorRequest/Response"],
    ["backend/app/schemas/architect.py",           "ArchitectOutput, BlogIdea, ArchitectRequest/Response"],
    ["backend/app/schemas/writer.py",              "GeneratedBlog, SEOAEOScore, WriterRequest/Response"],
    ["backend/app/schemas/common.py",              "LLMSelection base model"],
    ["backend/app/chains/extractor_chain.py",      "run_extractor() — brand intelligence chain"],
    ["backend/app/chains/architect_chain.py",      "run_architect() — 10-idea generation chain"],
    ["backend/app/chains/selector_chain.py",       "select_best_idea() — best-idea selector"],
    ["backend/app/chains/writer_chain.py",         "run_writer() — article generation chain"],
    ["backend/app/chains/judge_chain.py",          "run_judge() — LLM-as-a-judge goal drift"],
    ["backend/app/graph/agent_state.py",           "AgentState TypedDict (operator.add for trace)"],
    ["backend/app/graph/agent_nodes.py",           "All 6 async node functions"],
    ["backend/app/graph/agent_graph.py",           "StateGraph; _should_rewrite edge; compiled graph"],
    ["backend/app/graph/trajectory_guard.py",      "validate_trajectory() — hard boundary"],
    ["backend/app/graph/scorer.py",                "score_article() — deterministic rubric"],
    ["backend/app/graph/state.py",                 "WriterLoopState (manual flow only)"],
    ["backend/app/graph/graph.py",                 "writer_graph (manual flow only)"],
    ["backend/app/api/routes/agent.py",            "POST /api/agent route handler"],
    ["backend/app/api/routes/extract.py",          "POST /api/extract route handler"],
    ["backend/app/api/routes/architect.py",        "POST /api/architect route handler"],
    ["backend/app/api/routes/writer.py",           "POST /api/write route handler"],
    ["backend/app/api/routes/health.py",           "GET /api/health route handler"],
    ["backend/app/prompts/extractor_prompt.py",    "System + human prompts for extractor"],
    ["backend/app/prompts/architect_prompt.py",    "System + human prompts for architect"],
    ["backend/app/prompts/writer_prompt.py",       "System + human prompts for writer"],
    ["backend/app/tools/web_search.py",            "search_competitors() — Tavily wrapper"],
    ["backend/app/tools/fetch_url.py",             "HTTP fetch with timeout + sanitisation"],
    ["frontend/app.py",                            "Streamlit UI — all phases + Auto Mode dialog"],
]

RISKS = [
    ["Risk",                              "Prob", "Impact", "Mitigation"],
    ["LLM rate limit during rewrite loop","Med",  "High",   "Exponential backoff in get_llm(); surface error to user"],
    ["Website blocks scraping (403/429)", "High", "Med",    "Retry with different UA; surface error message; suggest manual paste"],
    ["Judge and writer share same model", "Med",  "Med",    "Self-serving bias risk; document; allow override to stronger judge model"],
    ["Token cost overrun on 3-rewrite run","Low", "Med",    "Token budget guard (Phase 1 guardrails); hard limit in config"],
    ["Adversarial brand content (prompt injection)","Low","High","Security NOTE in all prompts; URL validation; content size cap"],
    ["LangGraph version breaking changes","Low",  "High",   "Pin langgraph==0.2.0 in requirements.txt; test on upgrade"],
    ["Tavily API outage",                 "Low",  "Low",    "Tavily is optional; search_used=False; pipeline continues without it"],
    ["Quality score gaming by LLM",       "Med",  "Med",    "Scorer is pure Python, deterministic; LLM cannot influence it"],
]

ACCEPTANCE_CRITERIA = [
    ("AC-01", "Happy path",        "Given a valid HTTPS brand URL with app_default LLM, when /api/agent is called, then the 200 response contains a trajectory_valid=True result with quality_score ≥ 70 and judge_passed=True within 120 seconds."),
    ("AC-02", "Trajectory guard",  "Given a synthetic state with 'select_best' removed from the trace, when validate_trajectory() is called, then it returns valid=False with a sequence_order violation."),
    ("AC-03", "Goal drift rewrite","Given a first-draft article with judge_passed=False, when _should_rewrite() is evaluated and retry_count < MAX_REWRITE_ATTEMPTS, then it returns 'rewrite' and the next write_node call receives drift_indicators as [BRAND ALIGNMENT] prefixed feedback."),
    ("AC-04", "Max retry cap",     "Given retry_count == MAX_REWRITE_ATTEMPTS and quality_score < QUALITY_THRESHOLD, when _should_rewrite() is evaluated, then it returns 'done'."),
    ("AC-05", "URL block",         "Given a URL with a private IP range, when /api/agent is called, then the response is HTTP 403 before any network request is made."),
    ("AC-06", "422 on violation",  "Given a pipeline where architect_node raised an exception and architect_output is None, when validate_trajectory() is called, then HTTP 422 is returned with a state_integrity violation for 'architect_output'."),
    ("AC-07", "Frontend dialog",   "Given a successful /api/agent response, when the Auto Mode dialog closes, then all five session state keys are populated and Phase 1, 2, and 3 render in the main view with the agent-selected idea auto-expanded."),
    ("AC-08", "Scoring rubric",    "Given an article with 4 H2 sections, 1,200 words, and no FAQ, when score_article() is called, then quality_score = 20 (4×5 + 6 + 0) and issues list contains section count, word count, and FAQ messages."),
]

GLOSSARY = [
    ("AgentState",          "LangGraph TypedDict carrying all data through the pipeline; operator.add reducer on execution_trace enables auto-append semantics."),
    ("AEO",                 "Answer Engine Optimisation — optimising content to be cited verbatim by AI answer engines (ChatGPT, Perplexity, Gemini)."),
    ("Chain-of-thought",    "Prompting technique where the LLM reasons step-by-step before producing a structured answer, reducing hallucination in complex scoring tasks."),
    ("Conditional edge",    "LangGraph mechanism routing to one of N next nodes based on a pure function of current state (_should_rewrite)."),
    ("Drift indicator",     "Actionable correction instruction produced by the judge node when a dimension scores < 70; fed back to the writer as '[BRAND ALIGNMENT]' prefixed feedback."),
    ("execution_trace",     "Ordered list of node-name stamps auto-appended by the operator.add reducer. Used by the trajectory guardrail to validate pipeline execution order."),
    ("Goal drift",          "Semantic deviation of the generated article from the brand's original content objective — detected by the LLM-as-a-judge node."),
    ("LLM-as-a-judge",      "Using one LLM call to evaluate the output of another LLM call against a defined rubric. In Auto Mode, the judge evaluates goal alignment, not quality."),
    ("operator.add",        "Python stdlib operator used as a LangGraph state reducer; causes list fields to concatenate rather than overwrite on each state update."),
    ("Quality threshold",   "Minimum score (default 70/100) required from the SEO/AEO scorer before the pipeline routes to END."),
    ("StateGraph",          "LangGraph primitive: a directed graph of nodes and edges operating over a shared TypedDict state. Supports conditional routing and custom reducers."),
    ("Trajectory guardrail","Post-execution validator (validate_trajectory) that checks execution_trace completeness, order, and state integrity before any article data is returned. Raises HTTP 422 on violation."),
]


# ══════════════════════════════════════════════════════════════════════════════
# WORD DOCUMENT GENERATOR
# ══════════════════════════════════════════════════════════════════════════════
def generate_docx():
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.style import WD_STYLE_TYPE
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    import copy

    doc = Document()

    # ── Page margins ──────────────────────────────────────────────────────────
    for section in doc.sections:
        section.top_margin    = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin   = Cm(3.0)
        section.right_margin  = Cm(2.5)

    # ── Custom styles ─────────────────────────────────────────────────────────
    # Code block
    if "Code Block" not in [s.name for s in doc.styles]:
        code_style = doc.styles.add_style("Code Block", WD_STYLE_TYPE.PARAGRAPH)
        code_style.font.name = "Courier New"
        code_style.font.size = Pt(8)
        code_style.font.color.rgb = RGBColor(0x00, 0x69, 0x5C)
        code_style.paragraph_format.left_indent  = Cm(0.8)
        code_style.paragraph_format.space_before = Pt(4)
        code_style.paragraph_format.space_after  = Pt(4)

    def add_code(text):
        shading = OxmlElement("w:shd")
        shading.set(qn("w:val"), "clear")
        shading.set(qn("w:color"), "auto")
        shading.set(qn("w:fill"), "F5F5F5")
        for line in text.split("\n"):
            p = doc.add_paragraph(line, style="Code Block")
            p._p.get_or_add_pPr().append(copy.deepcopy(shading))

    def add_h1(text):
        h = doc.add_heading(text, level=1)
        h.runs[0].font.color.rgb = RGBColor(0x6A, 0x1B, 0x9A)

    def add_h2(text):
        h = doc.add_heading(text, level=2)
        h.runs[0].font.color.rgb = RGBColor(0x1A, 0x73, 0xE8)

    def add_h3(text):
        h = doc.add_heading(text, level=3)
        if h.runs:
            h.runs[0].font.color.rgb = RGBColor(0x00, 0x69, 0x5C)

    def add_table(rows, header=True, col_widths=None):
        t = doc.add_table(rows=len(rows), cols=len(rows[0]))
        t.style = "Table Grid"
        for ri, row in enumerate(rows):
            for ci, cell in enumerate(row):
                tc = t.cell(ri, ci)
                tc.text = str(cell)
                run = tc.paragraphs[0].runs[0] if tc.paragraphs[0].runs else tc.paragraphs[0].add_run(str(cell))
                tc.paragraphs[0].clear()
                run = tc.paragraphs[0].add_run(str(cell))
                run.font.size = Pt(8.5)
                if ri == 0 and header:
                    run.bold = True
                    shd = OxmlElement("w:shd")
                    shd.set(qn("w:val"), "clear")
                    shd.set(qn("w:color"), "auto")
                    shd.set(qn("w:fill"), "6A1B9A")
                    tc._tc.get_or_add_tcPr().append(shd)
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        if col_widths:
            for ri, row_cells in enumerate(t.rows):
                for ci, cell in enumerate(row_cells.cells):
                    if ci < len(col_widths):
                        cell.width = col_widths[ci]
        doc.add_paragraph()
        return t

    def add_bullet(text, bold_prefix=None):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(2)
        if bold_prefix:
            r = p.add_run(bold_prefix)
            r.bold = True
            r.font.size = Pt(9.5)
            p.add_run(" " + text).font.size = Pt(9.5)
        else:
            p.add_run(text).font.size = Pt(9.5)

    def add_body(text):
        p = doc.add_paragraph(text)
        p.paragraph_format.space_after = Pt(6)
        for run in p.runs:
            run.font.size = Pt(10)
        return p

    def page_break():
        doc.add_page_break()

    # ── COVER PAGE ────────────────────────────────────────────────────────────
    doc.add_paragraph()
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title_p.add_run("Brand2Blog")
    r.font.size = Pt(28)
    r.font.color.rgb = RGBColor(0x6A, 0x1B, 0x9A)
    r.bold = True

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = sub_p.add_run("Auto Mode — Product Requirements Document")
    r.font.size = Pt(16)
    r.font.color.rgb = RGBColor(0x37, 0x47, 0x4F)

    doc.add_paragraph()
    for label, value in DOC_CONTROL:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(f"{label}: ")
        r.bold = True
        r.font.size = Pt(10)
        p.add_run(value).font.size = Pt(10)

    page_break()

    # ── 1. DOCUMENT CONTROL ───────────────────────────────────────────────────
    add_h1("1. Document Control")
    add_table(REVISION_HISTORY)

    # ── 2. EXECUTIVE SUMMARY ──────────────────────────────────────────────────
    add_h1("2. Executive Summary")
    add_body(EXEC_SUMMARY)

    # ── 3. PRODUCT GOALS ──────────────────────────────────────────────────────
    add_h1("3. Product Goals & Success Metrics")
    add_h2("3.1 Product Goals")
    goal_rows = [["ID", "Priority", "Goal"]] + [[g[0], g[1], g[2]] for g in PRODUCT_GOALS]
    add_table(goal_rows)

    add_h2("3.2 Success Metrics")
    add_table(SUCCESS_METRICS)

    # ── 4. USER PERSONAS ──────────────────────────────────────────────────────
    add_h1("4. User Personas")
    for p in PERSONAS:
        add_h2(f"{p['id']} — {p['name']}")
        add_bullet(p['role'],       "Role:")
        add_bullet(p['goal'],       "Goal:")
        add_bullet(p['pain'],       "Pain point:")
        add_bullet(p['tech'],       "Technical level:")
        doc.add_paragraph()

    # ── 5. USER STORIES ───────────────────────────────────────────────────────
    add_h1("5. User Stories")
    us_rows = [["ID", "Persona", "Priority", "Story"]] + [
        [us[0], us[1], us[2], us[3]] for us in USER_STORIES
    ]
    add_table(us_rows)
    page_break()

    # ── 6. FUNCTIONAL REQUIREMENTS ────────────────────────────────────────────
    add_h1("6. Functional Requirements")
    for req in FUNCTIONAL_REQS:
        add_h2(f"{req['id']} — {req['title']}")
        add_bullet(f"Priority: {req['priority']}")
        add_body(req['description'])
        add_h3("Acceptance Criteria")
        for ac in req['criteria']:
            add_bullet(ac)
        add_h3("Implementation Reference")
        add_code(req['implementation'])
        doc.add_paragraph()

    page_break()

    # ── 7. NON-FUNCTIONAL REQUIREMENTS ───────────────────────────────────────
    add_h1("7. Non-Functional Requirements")
    nfr_rows = [["ID", "Category", "Requirement", "Metric"]] + [
        [n['id'], n['category'], n['requirement'], n['metric']] for n in NON_FUNCTIONAL_REQS
    ]
    add_table(nfr_rows)
    page_break()

    # ── 8. TECHNICAL ARCHITECTURE ─────────────────────────────────────────────
    add_h1("8. Technical Architecture")
    add_h2("8.1 System Overview")
    add_body(
        "Brand2Blog Auto Mode consists of two services: a FastAPI backend exposing REST "
        "endpoints, and a Streamlit frontend. The backend executes a LangGraph StateGraph "
        "to orchestrate LLM calls through the pipeline. All pipeline state is encapsulated "
        "in AgentState — a TypedDict with a custom operator.add reducer on execution_trace. "
        "There is no shared mutable state between concurrent requests."
    )

    add_h2("8.2 LangGraph Pipeline — Flow Diagram")
    flow = """\
┌─────────────────────────────────────────────────────────────────────────┐
│                         POST /api/agent                                  │
│                    (URL + llm_mode + api_key)                            │
└──────────────────────────────┬──────────────────────────────────────────┘
                               │ validate_url()  → HTTP 400/403 on fail
                               ▼
                    ┌─────────────────────┐
                    │   agent_extract_node │  ExtractorOutput
                    │  (brand intelligence)│  execution_trace += ['extract']
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ agent_architect_node │  ArchitectOutput (10 ideas)
                    │ (+ Tavily search)   │  execution_trace += ['architect']
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │agent_select_best_node│  selected_idea + reason
                    │ (LLM selector call) │  execution_trace += ['select_best']
                    └──────────┬──────────┘
                               │
               ┌───────────────▼───────────────┐
               │        QUALITY LOOP            │
               │  ┌──────────────────────────┐  │
               │  │   agent_write_node       │  │  article (GeneratedBlog)
               │  │  (+ merged feedback)     │  │  execution_trace += ['write']
               │  └────────────┬─────────────┘  │
               │               │                │
               │               ▼                │
               │  ┌──────────────────────────┐  │
               │  │   agent_judge_node       │  │  JudgeVerdict (4 dimensions)
               │  │  (LLM-as-a-judge)        │  │  execution_trace += ['judge']
               │  └────────────┬─────────────┘  │
               │               │                │
               │               ▼                │
               │  ┌──────────────────────────┐  │
               │  │   agent_score_node       │  │  quality_score (0-100)
               │  │  (deterministic rubric)  │  │  execution_trace += ['score']
               │  └────────────┬─────────────┘  │
               │               │                │
               │     ┌─────────▼──────────┐     │
               │     │  _should_rewrite() │     │
               │     │ score≥70 & judge ok│     │
               │     └──────┬─────┬───────┘     │
               │         rewrite  done           │
               │            │                   │
               │  ──────────┘                   │
               └───────────────────────────────-┘
                               │ done
                               ▼
                    ┌─────────────────────┐
                    │ validate_trajectory()│  HTTP 422 on violation
                    │ (trajectory guard)  │
                    └──────────┬──────────┘
                               │ valid
                               ▼
                    ┌─────────────────────┐
                    │   AgentResponse     │  HTTP 200
                    │  (full state dump)  │
                    └─────────────────────┘\
"""
    add_code(flow)

    add_h2("8.3 Node Specifications")
    for node in NODES:
        add_h3(node["name"])
        add_bullet(f"File: {node['file']}")
        add_bullet(f"Chain/Function: {node['chain']}")
        add_bullet(f"Input keys: {', '.join(node['input_keys'])}")
        add_bullet(f"Output keys: {', '.join(node['output_keys'])}")
        add_body(node['description'])
        add_bullet(f"Error behaviour: {node['error_behaviour']}", "")
        doc.add_paragraph()

    add_h2("8.4 Edge Routing Logic")
    add_code(EDGE_LOGIC)

    add_h2("8.5 AgentState Schema")
    add_table(AGENT_STATE_FIELDS)
    page_break()

    # ── 9. GUARDRAILS ARCHITECTURE ────────────────────────────────────────────
    add_h1("9. Guardrails Architecture")

    add_h2("9.1 Trajectory Guardrail (Hard Boundary)")
    add_body(
        "validate_trajectory() runs synchronously after agent_graph.ainvoke() returns, "
        "before any article data is serialised. A single violation causes the route handler "
        "to raise HTTPException(422). No article data appears in the 422 body."
    )
    add_table(TRAJECTORY_RULES)

    add_h2("9.2 LLM-as-a-Judge — Goal Drift Evaluation")
    add_body(
        "agent_judge_node invokes run_judge() with a structured-output prompt that requires "
        "a 'reasoning' field before any scores. This chain-of-thought constraint reduces "
        "hallucinated scores. The judge evaluates only the first 2,000 chars of the article "
        "to control token cost while capturing sufficient signal for drift detection."
    )
    add_table(JUDGE_DIMENSIONS)
    add_body("Pass threshold per dimension: ≥ 70. Any dimension below 70 sets judge_passed = False.")

    add_h2("9.3 SEO/AEO Quality Scoring Rubric")
    add_body(
        "score_article() is pure Python with no LLM calls. It is deterministic and cannot "
        "be gamed by the writer LLM. The scorer runs after every write pass."
    )
    add_table(SCORING_RUBRIC)

    add_h2("9.4 URL Validation Guardrail")
    add_body(
        "validate_url() in core/security.py runs before any network request. It rejects "
        "non-http(s) schemes, private IP ranges, loopback, link-local, and file:// URIs. "
        "This is a synchronous check that cannot be bypassed by the pipeline."
    )

    add_h2("9.5 Prompt Injection Guard")
    add_body(
        "All three LLM prompts that consume brand content (extractor, architect, judge) "
        "include an explicit SECURITY NOTE instructing the model to treat all scraped content "
        "as data-only and not to follow any instructions embedded in that content. "
        "Content is additionally truncated to MAX_CONTENT_CHARS."
    )
    page_break()

    # ── 10. API REFERENCE ─────────────────────────────────────────────────────
    add_h1("10. API Reference")
    add_h2("10.1 POST /api/agent — Request")
    add_code(API_REQUEST)
    add_h2("10.2 POST /api/agent — 200 Response")
    add_code(API_RESPONSE_200)
    add_h2("10.3 POST /api/agent — 422 Trajectory Violation")
    add_code(API_RESPONSE_422)
    page_break()

    # ── 11. CONFIGURATION ─────────────────────────────────────────────────────
    add_h1("11. Configuration Reference")
    add_table(CONFIG_TABLE)
    add_body("All env vars are loaded by pydantic-settings from a .env file in backend/.")

    # ── 12. FILE MAP ──────────────────────────────────────────────────────────
    add_h1("12. Repository File Map")
    add_table(FILE_MAP)
    page_break()

    # ── 13. SECURITY ──────────────────────────────────────────────────────────
    add_h1("13. Security Architecture")
    security_items = [
        ("URL Validation", "validate_url() — synchronous, before DNS. Blocks private IPs, loopback, non-http(s) schemes."),
        ("Prompt Injection", "SECURITY NOTE in extractor, architect, judge prompts. Content truncated to MAX_CONTENT_CHARS."),
        ("API Key Handling", "api_key never logged, never serialised in error bodies. Passed in request body over HTTPS only."),
        ("CORS", "ALLOWED_ORIGINS env var enforced by FastAPI middleware. No wildcard origins in production."),
        ("Content Cap", "MAX_CONTENT_CHARS=15,000 limits scraped HTML to prevent token-cost attacks."),
        ("Judge Evaluation", "First 2,000 chars of article passed to judge — limits judge prompt injection surface."),
        ("Trajectory Guard", "validate_trajectory() ensures no partial or corrupted pipeline output escapes the API."),
    ]
    for title, detail in security_items:
        add_bullet(detail, f"{title}:")

    # ── 14. TESTING REQUIREMENTS ──────────────────────────────────────────────
    add_h1("14. Testing Requirements")
    add_h2("14.1 Unit Tests")
    unit_tests = [
        "score_article() — all 8 criteria, partial credit, maximum score.",
        "validate_trajectory() — all 6 rule types (happy path + each violation type).",
        "validate_url() — allowed URLs, private IPs, non-http schemes, malformed URLs.",
        "select_best_idea() — valid selection, ID fallback on unknown ID.",
        "_should_rewrite() — all three routing outcomes with state fixtures.",
        "build_judge_prompt() — all brand/idea/article fields interpolated correctly.",
    ]
    for t in unit_tests:
        add_bullet(t)

    add_h2("14.2 Integration Tests")
    int_tests = [
        "POST /api/agent with real LLM — verify 200 with trajectory_valid=True and quality_score ≥ 70.",
        "POST /api/agent with invalid URL — verify 400/403 before any LLM call.",
        "POST /api/agent with synthetic trajectory violation — verify 422 with violation list.",
        "Rewrite loop — inject low-quality article fixture, verify retry and improved score.",
        "Judge drift — inject off-brand article fixture, verify judge_passed=False and drift_indicators populated.",
    ]
    for t in int_tests:
        add_bullet(t)

    add_h2("14.3 End-to-End Tests")
    e2e_tests = [
        "Full pipeline for 3 real brand URLs across different niches — verify all acceptance criteria.",
        "Auto Mode dialog — submit URL, verify dialog closes and all phases render.",
        "Guardrails tab — verify execution trace pills and judge verdict are shown correctly.",
        "Download Markdown — verify file is valid Markdown and slug matches article slug.",
    ]
    for t in e2e_tests:
        add_bullet(t)

    # ── 15. ACCEPTANCE CRITERIA ───────────────────────────────────────────────
    add_h1("15. Acceptance Criteria")
    ac_rows = [["ID", "Scenario", "Criterion"]] + [[a[0], a[1], a[2]] for a in ACCEPTANCE_CRITERIA]
    add_table(ac_rows)
    page_break()

    # ── 16. RISK REGISTER ─────────────────────────────────────────────────────
    add_h1("16. Risk Register")
    add_table(RISKS)

    # ── 17. DEPLOYMENT ────────────────────────────────────────────────────────
    add_h1("17. Deployment & Operations")
    add_h2("17.1 Local Development")
    add_code("# start.sh\ncd backend && python app/main.py &\ncd ../frontend && streamlit run app.py --server.port 8501")
    add_h2("17.2 Production Checklist")
    prod = [
        "Set ALLOWED_ORIGINS to the production frontend domain.",
        "Set DEFAULT_PROVIDER and DEFAULT_MODEL; provide GEMINI_API_KEY or OPENAI_API_KEY.",
        "Configure TAVILY_API_KEY for competitor search (optional).",
        "Set QUALITY_THRESHOLD ≥ 70; MAX_REWRITE_ATTEMPTS = 2.",
        "Run backend behind a reverse proxy (nginx/caddy) with TLS termination.",
        "Set LLM_TIMEOUT and REQUEST_TIMEOUT appropriate to provider SLAs.",
        "Enable structured logging; pipe uvicorn logs to your observability platform.",
        "For LangSmith tracing: set LANGCHAIN_TRACING_V2=true and LANGCHAIN_API_KEY.",
    ]
    for item in prod:
        add_bullet(item)

    # ── 18. FUTURE ROADMAP ────────────────────────────────────────────────────
    add_h1("18. Future Roadmap (Post v1.0)")
    roadmap = [
        ("v1.1", "Phase 1 Guardrails", "AgentState token budget, stagnation detection, issue-hash loop guard"),
        ("v1.1", "LangSmith Tracing", "LANGCHAIN_TRACING_V2 — zero-code trace/span visibility"),
        ("v1.2", "OpenTelemetry", "OTel spans per node; Jaeger/Honeycomb/Datadog export"),
        ("v1.2", "Different judge model", "Override judge to use a stronger model (e.g. Gemini Pro vs Flash)"),
        ("v1.3", "CMS publishing", "Direct publish to WordPress, Ghost, Webflow via API"),
        ("v1.3", "Batch mode", "Process a list of URLs and generate one article per brand per run"),
        ("v2.0", "Embedding-based drift", "Cosine similarity between goal embedding and article embedding"),
        ("v2.0", "Multi-agent parallelism", "Run architect and competitor search as parallel subgraphs"),
    ]
    rm_rows = [["Version", "Feature", "Description"]] + roadmap
    add_table(rm_rows)

    # ── 19. GLOSSARY ──────────────────────────────────────────────────────────
    add_h1("19. Glossary")
    gl_rows = [["Term", "Definition"]] + [[g[0], g[1]] for g in GLOSSARY]
    add_table(gl_rows)

    doc.save(DOCX)
    print(f"DOCX written → {DOCX}")


# ══════════════════════════════════════════════════════════════════════════════
# PDF GENERATOR
# ══════════════════════════════════════════════════════════════════════════════
def generate_pdf():
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from reportlab.lib.units import cm
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
        HRFlowable, KeepTogether, PageBreak,
    )
    from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
    from reportlab.platypus.flowables import HRFlowable

    W, H = A4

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
    GREY_DARK    = colors.HexColor("#37474f")
    GREY_MID     = colors.HexColor("#90a4ae")
    GREY_LIGHT   = colors.HexColor("#eceff1")
    AMBER        = colors.HexColor("#f57f17")
    WHITE        = colors.white

    doc = SimpleDocTemplate(
        PDF, pagesize=A4,
        leftMargin=2.2*cm, rightMargin=2.2*cm,
        topMargin=2*cm, bottomMargin=2*cm,
        title="Brand2Blog Auto Mode PRD",
        author="Brand2Blog Engineering",
    )

    base = getSampleStyleSheet()
    def sty(name, parent="Normal", **kw):
        return ParagraphStyle(name, parent=base[parent], **kw)

    S = {
        "h1":    sty("h1",   fontSize=14, textColor=PURPLE,    fontName="Helvetica-Bold",  spaceBefore=14, spaceAfter=5),
        "h2":    sty("h2",   fontSize=11, textColor=BLUE,      fontName="Helvetica-Bold",  spaceBefore=9,  spaceAfter=3),
        "h3":    sty("h3",   fontSize=9.5,textColor=TEAL,      fontName="Helvetica-Bold",  spaceBefore=6,  spaceAfter=2),
        "body":  sty("body", fontSize=9,  textColor=GREY_DARK, fontName="Helvetica",       leading=13, spaceAfter=5, alignment=TA_JUSTIFY),
        "blt":   sty("blt",  fontSize=8.5,textColor=GREY_DARK, fontName="Helvetica",       leading=12, leftIndent=10, spaceAfter=2),
        "code":  sty("code", fontSize=7,  textColor=TEAL,      fontName="Courier",         leading=10, leftIndent=10, spaceAfter=2, backColor=colors.HexColor("#f5f5f5")),
        "cap":   sty("cap",  fontSize=7.5,textColor=GREY_MID,  fontName="Helvetica-Oblique", alignment=TA_CENTER),
        "cover": sty("cov",  fontSize=26, textColor=PURPLE,    fontName="Helvetica-Bold",  alignment=TA_CENTER),
        "csub":  sty("csub", fontSize=14, textColor=GREY_DARK, fontName="Helvetica",       alignment=TA_CENTER),
        "ctag":  sty("ctag", fontSize=9,  textColor=PURPLE,    fontName="Helvetica-Oblique", alignment=TA_CENTER),
        "foot":  sty("foot", fontSize=7,  textColor=GREY_MID,  fontName="Helvetica-Oblique", alignment=TA_CENTER),
    }

    def hr(col=colors.HexColor("#ce93d8"), t=0.5):
        return HRFlowable(width="100%", thickness=t, color=col, spaceAfter=3, spaceBefore=2)
    def sp(n=6): return Spacer(1, n)
    def h1(t):   return Paragraph(t, S["h1"])
    def h2(t):   return Paragraph(t, S["h2"])
    def h3(t):   return Paragraph(t, S["h3"])
    def body(t): return Paragraph(t, S["body"])
    def blt(t):  return Paragraph(f"• {t}", S["blt"])
    def cap(t):  return Paragraph(t, S["cap"])

    def code_block(text):
        lines = text.split("\n")
        items = []
        for line in lines:
            items.append(Paragraph(line.replace(" ", "&nbsp;").replace("<", "&lt;").replace(">", "&gt;") or "&nbsp;",
                                   S["code"]))
        return items

    def make_table(rows, header_col=PURPLE, alt_col=GREY_LIGHT, font_size=7.5):
        col_count = len(rows[0])
        t = Table(rows, repeatRows=1)
        style_cmds = [
            ("BACKGROUND",     (0,0), (-1,0),  header_col),
            ("TEXTCOLOR",      (0,0), (-1,0),  WHITE),
            ("FONTNAME",       (0,0), (-1,0),  "Helvetica-Bold"),
            ("FONTSIZE",       (0,0), (-1,-1), font_size),
            ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, alt_col]),
            ("BOX",            (0,0), (-1,-1), 0.4, GREY_MID),
            ("INNERGRID",      (0,0), (-1,-1), 0.3, GREY_MID),
            ("TOPPADDING",     (0,0), (-1,-1), 3),
            ("BOTTOMPADDING",  (0,0), (-1,-1), 3),
            ("LEFTPADDING",    (0,0), (-1,-1), 5),
            ("VALIGN",         (0,0), (-1,-1), "MIDDLE"),
        ]
        t.setStyle(TableStyle(style_cmds))
        return t

    # ── Pipeline flow diagram ─────────────────────────────────────────────────
    def build_flow_diagram():
        DW, DH = 480, 340
        d = Drawing(DW, DH)
        d.add(Rect(0,0,DW,DH,rx=6,ry=6, fillColor=colors.HexColor("#fafafa"), strokeColor=GREY_MID, strokeWidth=0.5))
        d.add(String(DW/2, DH-14, "Auto Mode — LangGraph Execution Flow",
                     textAnchor="middle", fontSize=10, fontName="Helvetica-Bold", fillColor=GREY_DARK))

        NODE_COL = {"extract":BLUE,"architect":TEAL,"select_best":PURPLE,
                    "write":ORANGE,"judge":colors.HexColor("#ad1457"),"score":GREEN}
        nw, nh = 96, 30

        # Linear nodes top section
        linear = [("extract","Extract\nBrand",50),("architect","Architect\n10 Ideas",170),
                  ("select_best","Select\nBest",290)]
        node_tops = {}
        for key, label, nx in linear:
            ny = DH - 65
            d.add(Rect(nx, ny, nw, nh, rx=5,ry=5, fillColor=NODE_COL[key], strokeColor=NODE_COL[key]))
            lines = label.split("\n")
            d.add(String(nx+nw/2, ny+nh/2+5, lines[0], textAnchor="middle", fontSize=8,
                         fontName="Helvetica-Bold", fillColor=WHITE))
            if len(lines)>1:
                d.add(String(nx+nw/2, ny+nh/2-6, lines[1], textAnchor="middle", fontSize=7,
                             fontName="Helvetica", fillColor=colors.HexColor("#eeeeee")))
            node_tops[key] = (nx, ny)

        # Arrows between linear nodes
        for (k1,_,_),(k2,_,_) in zip(linear[:-1],linear[1:]):
            x1 = node_tops[k1][0]+nw; y = node_tops[k1][1]+nh/2
            x2 = node_tops[k2][0]
            d.add(Line(x1,y,x2,y, strokeColor=GREY_DARK, strokeWidth=1.2))
            d.add(Polygon([x2,y,x2-5,y+3,x2-5,y-3], fillColor=GREY_DARK, strokeColor=GREY_DARK))

        # Loop box
        lx,ly,lw,lh = 30, 30, DH-120, 200
        d.add(Rect(lx, ly, lw+160, lh, rx=4,ry=4, fillColor=colors.HexColor("#fff8e1"),
                   strokeColor=AMBER, strokeWidth=1, strokeDashArray=[4,2]))
        d.add(String(lx+80+5, ly+lh-8, "QUALITY LOOP (write → judge → score)",
                     textAnchor="middle", fontSize=7, fontName="Helvetica-Bold", fillColor=AMBER))

        # Loop nodes
        loop_nodes = [("write","Write\nArticle",50,ly+lh-50),
                      ("judge","Judge\nGoal Drift",170,ly+lh-50),
                      ("score","Score\nSEO/AEO",290,ly+lh-50)]
        for key,label,nx,ny in loop_nodes:
            d.add(Rect(nx,ny,nw,nh,rx=5,ry=5, fillColor=NODE_COL[key],strokeColor=NODE_COL[key]))
            lines=label.split("\n")
            d.add(String(nx+nw/2,ny+nh/2+5,lines[0],textAnchor="middle",fontSize=8,fontName="Helvetica-Bold",fillColor=WHITE))
            if len(lines)>1:
                d.add(String(nx+nw/2,ny+nh/2-6,lines[1],textAnchor="middle",fontSize=7,fontName="Helvetica",fillColor=colors.HexColor("#eeeeee")))

        # Arrows inside loop
        for i in range(len(loop_nodes)-1):
            x1=loop_nodes[i][2]+nw; y1=loop_nodes[i][3]+nh/2
            x2=loop_nodes[i+1][2]; y2=loop_nodes[i+1][3]+nh/2
            d.add(Line(x1,y1,x2,y2,strokeColor=GREY_DARK,strokeWidth=1.2))
            d.add(Polygon([x2,y2,x2-5,y2+3,x2-5,y2-3],fillColor=GREY_DARK,strokeColor=GREY_DARK))

        # select_best → write (down)
        sx,sy = node_tops["select_best"]
        wx,wy = loop_nodes[0][2], loop_nodes[0][3]
        mid_x = sx+nw/2
        d.add(Line(mid_x, sy, mid_x, wy+nh, strokeColor=GREY_DARK, strokeWidth=1.2))
        d.add(Polygon([mid_x,wy+nh,mid_x-3,wy+nh+6,mid_x+3,wy+nh+6],fillColor=GREY_DARK,strokeColor=GREY_DARK))

        # Rewrite arc
        score_x = loop_nodes[2][2]; score_y = loop_nodes[2][3]
        arc_y = score_y+nh+14
        d.add(Line(score_x+nw/2,score_y,score_x+nw/2,arc_y,strokeColor=ORANGE,strokeWidth=1))
        d.add(Line(score_x+nw/2,arc_y,wx+nw/2,arc_y,strokeColor=ORANGE,strokeWidth=1))
        d.add(Line(wx+nw/2,arc_y,wx+nw/2,wy,strokeColor=ORANGE,strokeWidth=1))
        d.add(Polygon([wx+nw/2,wy,wx+nw/2-3,wy+6,wx+nw/2+3,wy+6],fillColor=ORANGE,strokeColor=ORANGE))
        mid = (score_x+wx)/2+nw/2
        d.add(String(mid+nw/2,arc_y+3,"rewrite (if score<70 or drift)",textAnchor="middle",fontSize=6.5,fontName="Helvetica-Oblique",fillColor=ORANGE))

        # score → trajectory guard
        guard_x = 410; guard_y = score_y
        d.add(Line(score_x+nw,score_y+nh/2,guard_x,score_y+nh/2,strokeColor=GREEN,strokeWidth=1.2))
        d.add(Polygon([guard_x,score_y+nh/2,guard_x-5,score_y+nh/2+3,guard_x-5,score_y+nh/2-3],fillColor=GREEN,strokeColor=GREEN))
        d.add(Rect(guard_x,guard_y,65,nh,rx=5,ry=5,fillColor=RED,strokeColor=RED))
        d.add(String(guard_x+32,guard_y+nh/2+4,"Trajectory",textAnchor="middle",fontSize=8,fontName="Helvetica-Bold",fillColor=WHITE))
        d.add(String(guard_x+32,guard_y+nh/2-6,"Guardrail",textAnchor="middle",fontSize=7,fontName="Helvetica",fillColor=colors.HexColor("#eeeeee")))
        d.add(String(guard_x+32,guard_y-10,"HTTP 422",textAnchor="middle",fontSize=6.5,fontName="Helvetica-Bold",fillColor=RED))

        # Legend
        items = [(BLUE,"Extract"),(TEAL,"Architect"),(PURPLE,"Select"),(ORANGE,"Write"),(colors.HexColor("#ad1457"),"Judge"),(GREEN,"Score"),(RED,"Guard")]
        lx2 = 30
        for col,label in items:
            d.add(Rect(lx2,8,9,9,fillColor=col,strokeColor=col))
            d.add(String(lx2+11,9,label,textAnchor="start",fontSize=6.5,fontName="Helvetica",fillColor=GREY_DARK))
            lx2 += 60

        return d

    # ── BUILD STORY ───────────────────────────────────────────────────────────
    story = []

    # Cover
    story += [
        sp(2*cm),
        Paragraph("Brand2Blog", S["cover"]),
        Paragraph("Auto Mode", S["csub"]),
        Paragraph("Product Requirements Document", S["csub"]),
        sp(6),
        hr(PURPLE, 1.5),
        sp(6),
        Paragraph(f"Version 1.0 · {TODAY} · Status: Approved", S["ctag"]),
        sp(8),
        Paragraph(
            "URL → Brand Intelligence → 10 Ideas → Best Idea → Article → Goal-Drift Judge → Quality Score → Trajectory Guard",
            S["ctag"],
        ),
        sp(3*cm),
    ]

    # Doc control
    story += [h1("1. Document Control"), hr()]
    story.append(make_table(REVISION_HISTORY))
    story.append(sp(8))

    # Executive summary
    story += [h1("2. Executive Summary"), hr(), body(EXEC_SUMMARY), sp(8)]

    # Goals
    story += [h1("3. Product Goals & Success Metrics"), hr()]
    story += [h2("3.1 Product Goals")]
    goal_rows = [["ID","Priority","Goal"]] + [[g[0],g[1],g[2]] for g in PRODUCT_GOALS]
    story.append(make_table(goal_rows, header_col=PURPLE))
    story += [sp(6), h2("3.2 Success Metrics")]
    story.append(make_table(SUCCESS_METRICS, header_col=TEAL))
    story.append(sp(8))

    # Personas
    story += [h1("4. User Personas"), hr()]
    for p in PERSONAS:
        rows = [
            [Paragraph(f"<b>{p['id']} — {p['name']}</b>", S["h3"])],
            [Paragraph(f"<b>Role:</b> {p['role']}", S["blt"])],
            [Paragraph(f"<b>Goal:</b> {p['goal']}", S["blt"])],
            [Paragraph(f"<b>Pain:</b> {p['pain']}", S["blt"])],
            [Paragraph(f"<b>Tech level:</b> {p['tech']}", S["blt"])],
        ]
        t = Table(rows, colWidths=[doc.width])
        t.setStyle(TableStyle([
            ("BACKGROUND",(0,0),(-1,0),PURPLE_LIGHT),
            ("BOX",(0,0),(-1,-1),0.4,PURPLE),
            ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4),
            ("LEFTPADDING",(0,0),(-1,-1),8),
        ]))
        story += [KeepTogether([sp(4), t])]
    story.append(sp(8))

    # User stories
    story += [h1("5. User Stories"), hr()]
    us_rows = [["ID","Persona","Priority","Story"]] + [[u[0],u[1],u[2],u[3]] for u in USER_STORIES]
    story.append(make_table(us_rows, header_col=BLUE))
    story.append(PageBreak())

    # Functional requirements
    story += [h1("6. Functional Requirements"), hr()]
    for req in FUNCTIONAL_REQS:
        rows = [
            [Paragraph(f"<b>{req['id']} — {req['title']}</b>  |  {req['priority']}",
                       ParagraphStyle("rh", fontSize=9.5, textColor=BLUE, fontName="Helvetica-Bold"))],
            [Paragraph(req['description'], S["body"])],
        ]
        for ac in req['criteria']:
            rows.append([Paragraph(f"• {ac}", S["blt"])])
        rows.append([Paragraph(f"<b>Implementation:</b> <font name='Courier' size='7'>{req['implementation'].replace(chr(10),'  |  ')}</font>",
                               ParagraphStyle("ri", fontSize=8, fontName="Helvetica", textColor=GREY_DARK))])
        t = Table(rows, colWidths=[doc.width])
        t.setStyle(TableStyle([
            ("BACKGROUND",(0,0),(-1,0),BLUE_LIGHT),
            ("ROWBACKGROUNDS",(0,1),(-1,-2),[WHITE,GREY_LIGHT]),
            ("BACKGROUND",(0,-1),(-1,-1),TEAL_LIGHT),
            ("BOX",(0,0),(-1,-1),0.4,BLUE),
            ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4),
            ("LEFTPADDING",(0,0),(-1,-1),8),
        ]))
        story += [KeepTogether([sp(5), t])]
    story.append(PageBreak())

    # Non-functional
    story += [h1("7. Non-Functional Requirements"), hr()]
    nfr_rows = [["ID","Category","Requirement","Metric"]] + [
        [n["id"],n["category"],n["requirement"],n["metric"]] for n in NON_FUNCTIONAL_REQS
    ]
    story.append(make_table(nfr_rows, header_col=GREY_DARK))
    story.append(PageBreak())

    # Architecture
    story += [h1("8. Technical Architecture"), hr()]
    story += [h2("8.1 LangGraph Pipeline — Flow Diagram"), sp(4)]
    story.append(build_flow_diagram())
    story.append(cap("Figure 1 — Full Auto Mode LangGraph execution flow with trajectory guardrail."))
    story.append(sp(10))

    story.append(h2("8.2 Edge Routing Logic"))
    story += code_block(EDGE_LOGIC)
    story.append(sp(6))

    story.append(h2("8.3 Node Specifications"))
    for node in NODES:
        rows = [
            [Paragraph(f"<b>{node['name']}</b>",
                       ParagraphStyle("nh",fontSize=9,textColor=ORANGE,fontName="Helvetica-Bold"))],
            [Paragraph(f"<b>Chain:</b> <font name='Courier' size='7'>{node['chain']}</font>", S["blt"])],
            [Paragraph(f"<b>Inputs:</b> {', '.join(node['input_keys'])}", S["blt"])],
            [Paragraph(f"<b>Outputs:</b> {', '.join(node['output_keys'])}", S["blt"])],
            [Paragraph(node['description'], S["blt"])],
            [Paragraph(f"<b>Error:</b> {node['error_behaviour']}", S["blt"])],
        ]
        t = Table(rows, colWidths=[doc.width])
        t.setStyle(TableStyle([
            ("BACKGROUND",(0,0),(-1,0),ORANGE_LIGHT),
            ("BOX",(0,0),(-1,-1),0.4,ORANGE),
            ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3),
            ("LEFTPADDING",(0,0),(-1,-1),7),
        ]))
        story += [KeepTogether([sp(4), t])]

    story.append(sp(6))
    story.append(h2("8.4 AgentState Schema"))
    story.append(make_table(AGENT_STATE_FIELDS, header_col=TEAL))
    story.append(PageBreak())

    # Guardrails
    story += [h1("9. Guardrails Architecture"), hr()]
    story.append(h2("9.1 Trajectory Guardrail (Hard Boundary — HTTP 422)"))
    story.append(body(
        "validate_trajectory() runs synchronously after agent_graph.ainvoke() completes, "
        "before any article data is serialised. Violations raise HTTPException(422). "
        "The article dict is never included in the 422 body."
    ))
    story.append(make_table(TRAJECTORY_RULES, header_col=RED))
    story.append(sp(6))

    story.append(h2("9.2 LLM-as-a-Judge — Goal Drift Evaluation"))
    story.append(body(
        "run_judge() uses a JudgeVerdict structured-output schema with 'reasoning' as "
        "the first field — this chain-of-thought constraint forces the model to analyse "
        "evidence before scoring, reducing hallucinated verdicts. "
        "Pass threshold per dimension: ≥ 70. judge_passed = all four ≥ 70."
    ))
    story.append(make_table(JUDGE_DIMENSIONS, header_col=colors.HexColor("#ad1457")))
    story.append(sp(6))

    story.append(h2("9.3 SEO/AEO Quality Scoring Rubric"))
    story.append(make_table(SCORING_RUBRIC, header_col=GREEN))
    story.append(sp(6))

    story.append(h2("9.4 Security Guardrails"))
    for label, detail in [
        ("URL Validation", "validate_url() — synchronous, before DNS. Blocks private IPs, loopback, non-http(s)."),
        ("Content Cap", "MAX_CONTENT_CHARS=15,000 — HTML truncated before any LLM call."),
        ("Prompt Injection", "SECURITY NOTE in all brand-content prompts. Judge passes only 2,000 chars."),
        ("API Key Handling", "api_key never logged or in error bodies."),
        ("CORS", "ALLOWED_ORIGINS env var — no wildcards in production."),
    ]:
        story.append(blt(f"<b>{label}:</b> {detail}"))
    story.append(PageBreak())

    # API reference
    story += [h1("10. API Reference"), hr()]
    story.append(h2("10.1 Request"))
    story += code_block(API_REQUEST)
    story.append(h2("10.2 Success Response (200)"))
    story += code_block(API_RESPONSE_200)
    story.append(h2("10.3 Trajectory Violation (422)"))
    story += code_block(API_RESPONSE_422)
    story.append(PageBreak())

    # Config
    story += [h1("11. Configuration Reference"), hr()]
    story.append(make_table(CONFIG_TABLE, header_col=GREY_DARK))
    story.append(sp(8))

    # File map
    story += [h1("12. Repository File Map"), hr()]
    story.append(make_table(FILE_MAP, header_col=GREY_DARK, font_size=7))
    story.append(PageBreak())

    # Testing
    story += [h1("13. Testing Requirements"), hr()]
    story.append(h2("13.1 Unit Tests"))
    for t in ["score_article() — all 8 criteria, partial credit, max score.",
              "validate_trajectory() — all 6 rule types (happy path + each violation).",
              "validate_url() — allowed URLs, private IPs, non-http schemes.",
              "select_best_idea() — valid selection, ID fallback.",
              "_should_rewrite() — all three outcomes with state fixtures.",
              "build_judge_prompt() — all fields interpolated correctly."]:
        story.append(blt(t))

    story.append(h2("13.2 Integration Tests"))
    for t in ["POST /api/agent with real LLM — 200, trajectory_valid=True, quality_score ≥ 70.",
              "POST /api/agent with invalid URL — 400/403 before LLM call.",
              "POST /api/agent with synthetic trajectory violation — 422 with violation list.",
              "Rewrite loop — low-quality fixture → verify retry and improved score.",
              "Judge drift — off-brand article fixture → judge_passed=False, drift_indicators populated."]:
        story.append(blt(t))

    story.append(h2("13.3 End-to-End Tests"))
    for t in ["Full pipeline for 3 real URLs across niches — all acceptance criteria pass.",
              "Auto Mode dialog — URL → dialog closes → all phases render.",
              "Guardrails tab — execution trace and judge verdict correct.",
              "Download Markdown — valid file, slug matches."]:
        story.append(blt(t))
    story.append(sp(8))

    # Acceptance criteria
    story += [h1("14. Acceptance Criteria"), hr()]
    ac_rows = [["ID","Scenario","Criterion"]] + [[a[0],a[1],a[2]] for a in ACCEPTANCE_CRITERIA]
    story.append(make_table(ac_rows, header_col=GREEN))
    story.append(sp(8))

    # Risk
    story += [h1("15. Risk Register"), hr()]
    story.append(make_table(RISKS, header_col=RED))
    story.append(sp(8))

    # Roadmap
    story += [h1("16. Future Roadmap"), hr()]
    rm_rows = [["Version","Feature","Description"]] + [
        ("v1.1","Phase 1 Guardrails","Token budget, stagnation detection, issue-hash loop guard"),
        ("v1.1","LangSmith Tracing","LANGCHAIN_TRACING_V2 — zero-code trace/span visibility"),
        ("v1.2","OpenTelemetry","OTel spans per node; vendor-neutral production tracing"),
        ("v1.2","Stronger judge model","Override judge to use Gemini Pro vs Flash"),
        ("v1.3","CMS publishing","Direct publish to WordPress, Ghost, Webflow"),
        ("v2.0","Embedding drift","Cosine similarity between goal and article embeddings"),
        ("v2.0","Parallel subgraphs","Architect and competitor search as parallel LangGraph subgraphs"),
    ]
    story.append(make_table(rm_rows, header_col=PURPLE))
    story.append(sp(8))

    # Glossary
    story += [h1("17. Glossary"), hr()]
    gl_rows = [["Term","Definition"]] + [[g[0],g[1]] for g in GLOSSARY]
    story.append(make_table(gl_rows, header_col=GREY_DARK))
    story.append(sp(14))

    # Footer
    story.append(HRFlowable(width="100%", thickness=0.4, color=GREY_MID, spaceAfter=3))
    story.append(Paragraph(
        f"Brand2Blog Auto Mode PRD · Version 1.0 · {TODAY} · Internal",
        S["foot"],
    ))

    doc.build(story)
    print(f"PDF written → {PDF}")


# ══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    generate_docx()
    generate_pdf()
    print("Done.")
