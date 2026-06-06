from app.core.llm import get_llm
from app.chains.extractor_chain import run_extractor
from app.chains.architect_chain import run_architect
from app.chains.selector_chain import select_best_idea
from app.chains.writer_chain import run_writer
from app.chains.judge_chain import run_judge
from app.graph.scorer import score_article
from app.graph.agent_state import AgentState


async def agent_extract_node(state: AgentState) -> dict:
    llm, provider, model = get_llm(state["llm_mode"], state.get("api_key"))
    result = await run_extractor(state["url"], llm, provider, model)
    return {
        "extractor_output": result.model_dump(),
        "execution_trace": ["extract"],
    }


async def agent_architect_node(state: AgentState) -> dict:
    llm, provider, model = get_llm(state["llm_mode"], state.get("api_key"))
    result, _ = await run_architect(
        state["extractor_output"], [], llm, provider, model
    )
    return {
        "architect_output": result.model_dump(),
        "execution_trace": ["architect"],
    }


async def agent_select_best_node(state: AgentState) -> dict:
    llm, _, _ = get_llm(state["llm_mode"], state.get("api_key"))
    ideas = state["architect_output"]["blog_ideas"]
    selected, reason = await select_best_idea(ideas, state["extractor_output"], llm)
    return {
        "selected_idea": selected,
        "selection_reason": reason,
        "execution_trace": ["select_best"],
    }


async def agent_write_node(state: AgentState) -> dict:
    retry_count = state.get("retry_count", 0)

    feedback: list[str] = []
    if retry_count > 0:
        feedback += state.get("quality_issues") or []
        feedback += [
            f"[BRAND ALIGNMENT] {ind}"
            for ind in (state.get("drift_indicators") or [])
        ]

    llm, provider, model = get_llm(state["llm_mode"], state.get("api_key"))
    article = await run_writer(
        state["extractor_output"],
        state["selected_idea"],
        llm,
        provider,
        model,
        feedback=feedback or None,
    )
    return {
        "article": article.model_dump(),
        "retry_count": retry_count + 1,
        "execution_trace": ["write"],
    }


async def agent_judge_node(state: AgentState) -> dict:
    llm, _, _ = get_llm(state["llm_mode"], state.get("api_key"))
    verdict = await run_judge(
        state["extractor_output"],
        state["selected_idea"],
        state["article"],
        llm,
    )
    drift_indicators = verdict.drift_indicators if not verdict.aligned else []
    return {
        "judge_verdict": verdict.model_dump(),
        "judge_passed": verdict.aligned,
        "drift_indicators": drift_indicators,
        "execution_trace": ["judge"],
    }


async def agent_score_node(state: AgentState) -> dict:
    from app.schemas.writer import GeneratedBlog

    article = GeneratedBlog(**state["article"])
    primary_keyword = state["selected_idea"].get("primary_keyword", "")
    score, issues = score_article(article, primary_keyword)
    return {
        "quality_score": score,
        "quality_issues": issues,
        "execution_trace": ["score"],
    }
