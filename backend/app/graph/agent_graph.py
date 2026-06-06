from langgraph.graph import StateGraph, END
from app.graph.agent_state import AgentState
from app.graph.agent_nodes import (
    agent_extract_node,
    agent_architect_node,
    agent_select_best_node,
    agent_write_node,
    agent_judge_node,
    agent_score_node,
)
from app.core.config import settings


def _should_rewrite(state: AgentState) -> str:
    """
    Route after scoring.

    A rewrite is triggered when retries remain AND either:
      - quality_score is below threshold (SEO/AEO issues), or
      - judge_passed is False (goal drift detected by LLM-as-a-judge).

    Both conditions are cleared independently on each pass:
    quality_issues are set by score_node; drift_indicators by judge_node.
    The writer receives both as merged feedback.
    """
    if state.get("retry_count", 0) >= settings.MAX_REWRITE_ATTEMPTS:
        return "done"

    quality_ok  = state["quality_score"] >= settings.QUALITY_THRESHOLD
    judge_ok    = state.get("judge_passed", True)  # default True if no judge ran

    if quality_ok and judge_ok:
        return "done"

    return "rewrite"


def build_agent_graph():
    """
    Full autonomous pipeline with LLM-as-a-judge:

      extract → architect → select_best → write → judge → score → [rewrite?]
                                                                      ↙ rewrite ↗
                                                                         done → END

    The judge evaluates goal alignment (brand / topic / audience / tone) after
    every write pass. Drift indicators feed back into the writer alongside
    quality issues on the next rewrite.
    """
    builder = StateGraph(AgentState)

    builder.add_node("extract",      agent_extract_node)
    builder.add_node("architect",    agent_architect_node)
    builder.add_node("select_best",  agent_select_best_node)
    builder.add_node("write",        agent_write_node)
    builder.add_node("judge",        agent_judge_node)
    builder.add_node("score",        agent_score_node)

    builder.set_entry_point("extract")
    builder.add_edge("extract",     "architect")
    builder.add_edge("architect",   "select_best")
    builder.add_edge("select_best", "write")
    builder.add_edge("write",       "judge")   # judge runs after every write pass
    builder.add_edge("judge",       "score")
    builder.add_conditional_edges(
        "score",
        _should_rewrite,
        {"rewrite": "write", "done": END},
    )

    return builder.compile()


agent_graph = build_agent_graph()
