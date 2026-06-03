from typing import TypedDict, Optional, List


class WriterLoopState(TypedDict):
    """State for the writer quality loop graph."""
    extractor_output: dict
    selected_idea: dict
    llm_mode: str
    api_key: Optional[str]
    article: Optional[dict]
    quality_score: int
    quality_issues: List[str]
    retry_count: int
