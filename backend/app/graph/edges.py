from app.graph.state import WriterLoopState
from app.core.config import settings


def should_rewrite(state: WriterLoopState) -> str:
    """
    Route after scoring:
    - 'rewrite' if score is below threshold and retries remain
    - 'done' otherwise
    """
    if state["quality_score"] >= settings.QUALITY_THRESHOLD:
        return "done"
    if state["retry_count"] >= settings.MAX_REWRITE_ATTEMPTS:
        return "done"
    return "rewrite"
