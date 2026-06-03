from langgraph.graph import StateGraph, END
from app.graph.state import WriterLoopState
from app.graph.nodes import write_node, score_node
from app.graph.edges import should_rewrite


def build_writer_graph():
    """
    Writer quality loop graph:
      write_node → score_node → [should_rewrite?]
                                     ↙ rewrite ↗
                                        done → END
    """
    builder = StateGraph(WriterLoopState)

    builder.add_node("write", write_node)
    builder.add_node("score", score_node)

    builder.set_entry_point("write")
    builder.add_edge("write", "score")
    builder.add_conditional_edges(
        "score",
        should_rewrite,
        {"rewrite": "write", "done": END},
    )

    return builder.compile()


# Module-level singleton to avoid rebuilding on every request
writer_graph = build_writer_graph()
