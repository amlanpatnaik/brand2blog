import operator
from typing import Annotated, TypedDict, Optional, List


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
    judge_verdict: Optional[dict]
    judge_passed: bool
    drift_indicators: List[str]
    # Trajectory guardrail — operator.add reducer auto-appends each node's stamp
    execution_trace: Annotated[List[str], operator.add]
