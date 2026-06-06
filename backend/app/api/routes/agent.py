from fastapi import APIRouter, HTTPException
from app.schemas.agent import AgentRequest, AgentResponse
from app.schemas.writer import GeneratedBlog, SEOAEOScore
from app.core.security import validate_url
from app.graph.agent_graph import agent_graph
from app.graph.agent_state import AgentState
from app.graph.trajectory_guard import validate_trajectory

router = APIRouter()


@router.post("/agent", response_model=AgentResponse)
async def run_agent(request: AgentRequest):
    """
    Fully autonomous pipeline: URL → extract → 10 ideas → pick best →
    write → judge → score → quality loop.

    A trajectory guardrail runs after the graph completes. If the pipeline
    skipped any mandatory node, ran nodes out of order, or left expected state
    keys empty, this endpoint returns HTTP 422 with a full violation report.
    No article is returned on a trajectory violation.
    """
    try:
        validate_url(request.url)

        initial_state: AgentState = {
            "url": request.url,
            "llm_mode": request.llm_mode,
            "api_key": request.api_key,
            "extractor_output": None,
            "architect_output": None,
            "selected_idea": None,
            "selection_reason": "",
            "article": None,
            "quality_score": 0,
            "quality_issues": [],
            "retry_count": 0,
            "judge_verdict": None,
            "judge_passed": True,
            "drift_indicators": [],
            "execution_trace": [],
        }

        final_state = await agent_graph.ainvoke(initial_state)

        # ── Trajectory guardrail — hard boundary ──────────────────────────────
        trajectory = validate_trajectory(final_state)
        if not trajectory.valid:
            raise HTTPException(
                status_code=422,
                detail={
                    "error": "trajectory_violation",
                    "message": (
                        "Agent did not follow the expected execution sequence. "
                        "No article is returned when the pipeline trajectory is violated."
                    ),
                    "execution_trace": trajectory.execution_trace,
                    "violations": [v.model_dump() for v in trajectory.violations],
                },
            )

        article = GeneratedBlog(**final_state["article"])
        score = final_state["quality_score"]
        issues = final_state["quality_issues"]
        rewrite_count = max(0, final_state["retry_count"] - 1)
        article.seo_aeo_score = SEOAEOScore(overall_score=score, issues=issues)

        return AgentResponse(
            status="success",
            extractor_output=final_state["extractor_output"],
            architect_output=final_state["architect_output"],
            selected_idea=final_state["selected_idea"],
            article=article.model_dump(),
            quality_score=score,
            rewrite_count=rewrite_count,
            quality_issues=issues,
            selection_reason=final_state.get("selection_reason", ""),
            judge_verdict=final_state.get("judge_verdict"),
            judge_passed=final_state.get("judge_passed", True),
            drift_indicators=final_state.get("drift_indicators", []),
            execution_trace=final_state.get("execution_trace", []),
            trajectory_valid=True,
            loop_cycles=trajectory.loop_cycles,
        )
    except HTTPException:
        raise
    except Exception as e:
        return AgentResponse(status="error", error=str(e))
