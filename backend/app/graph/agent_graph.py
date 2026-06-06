from langgraph.graph import StateGraph, END
from app.graph.agent_state import AgentState
from app.graph.agent_nodes import (
    agent_extract_node,
    agent_architect_node,
    agent_select_best_node,
    agent_write_node,
    agent_score_node,
)
from app.core.config import settings


def _should_rewrite(state: AgentState) -> str:
    if state["quality_score"] >= settings.QUALITY_THRESHOLD:
        return "done"
    if state.get("retry_count", 0) >= settings.MAX_REWRITE_ATTEMPTS:
        return "done"
    return "rewrite"


def build_agent_graph():
    """
    Full autonomous pipeline:
      extract → architect → select_best → write → score → [rewrite?]
                                                               ↙ rewrite ↗
                                                                  done → END
    """
    builder = StateGraph(AgentState)

    builder.add_node("extract", agent_extract_node)
    builder.add_node("architect", agent_architect_node)
    builder.add_node("select_best", agent_select_best_node)
    builder.add_node("write", agent_write_node)
    builder.add_node("score", agent_score_node)

    builder.set_entry_point("extract")
    builder.add_edge("extract", "architect")
    builder.add_edge("architect", "select_best")
    builder.add_edge("select_best", "write")
    builder.add_edge("write", "score")
    builder.add_conditional_edges(
        "score",
        _should_rewrite,
        {"rewrite": "write", "done": END},
    )

    return builder.compile()


agent_graph = build_agent_graph()
