from fastapi import APIRouter
from app.schemas.writer import WriterRequest, WriterResponse, GeneratedBlog, SEOAEOScore
from app.graph.graph import writer_graph
from app.graph.state import WriterLoopState

router = APIRouter()


@router.post("/write", response_model=WriterResponse)
async def write(request: WriterRequest):
    """
    Runs the LangGraph writer quality loop:
      write → score → rewrite (if score < threshold) → score → ... → done
    Max rewrites controlled by MAX_REWRITE_ATTEMPTS setting.
    """
    try:
        initial_state: WriterLoopState = {
            "extractor_output": request.extractor_output,
            "selected_idea": request.selected_idea,
            "llm_mode": request.llm_mode,
            "api_key": request.api_key,
            "article": None,
            "quality_score": 0,
            "quality_issues": [],
            "retry_count": 0,
        }

        final_state = await writer_graph.ainvoke(initial_state)

        article = GeneratedBlog(**final_state["article"])
        score = final_state["quality_score"]
        issues = final_state["quality_issues"]
        rewrite_count = max(0, final_state["retry_count"] - 1)

        article.seo_aeo_score = SEOAEOScore(overall_score=score, issues=issues)

        return WriterResponse(
            status="success",
            data=article,
            quality_score=score,
            rewrite_count=rewrite_count,
            quality_issues=issues,
        )
    except Exception as e:
        return WriterResponse(status="error", error=str(e))
