from app.core.llm import get_llm
from app.chains.writer_chain import run_writer
from app.graph.state import WriterLoopState
from app.graph.scorer import score_article


async def write_node(state: WriterLoopState) -> dict:
    """Write (or rewrite) the article. On retries, passes quality issues as feedback."""
    retry_count = state.get("retry_count", 0)
    feedback = state.get("quality_issues") if retry_count > 0 else None

    llm, provider, model = get_llm(state["llm_mode"], state.get("api_key"))
    article = await run_writer(
        state["extractor_output"],
        state["selected_idea"],
        llm,
        provider,
        model,
        feedback=feedback,
    )

    return {
        "article": article.model_dump(),
        "retry_count": retry_count + 1,
    }


async def score_node(state: WriterLoopState) -> dict:
    """Score the article and collect issues for potential rewrite."""
    from app.schemas.writer import GeneratedBlog

    article = GeneratedBlog(**state["article"])
    primary_keyword = state["selected_idea"].get("primary_keyword", "")
    score, issues = score_article(article, primary_keyword)

    return {
        "quality_score": score,
        "quality_issues": issues,
    }
