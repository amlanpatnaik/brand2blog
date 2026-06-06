from typing import TypedDict, Optional, List


class AgentState(TypedDict):
    url: str
    llm_mode: str
    api_key: Optional[str]
    extractor_output: Optional[dict]
    architect_output: Optional[dict]
    selected_idea: Optional[dict]
    selection_reason: str
    article: Optional[dict]
    quality_score: int
    quality_issues: List[str]
    retry_count: int
    # LLM-as-a-judge fields
    judge_verdict: Optional[dict]   # JudgeVerdict.model_dump()
    judge_passed: bool              # True when all dimensions >= 70
    drift_indicators: List[str]     # actionable corrections fed back to writer
