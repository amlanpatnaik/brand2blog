from pydantic import BaseModel
from typing import Optional, List
from .common import LLMSelection


class AgentRequest(LLMSelection):
    url: str


class AgentResponse(BaseModel):
    status: str
    extractor_output: Optional[dict] = None
    architect_output: Optional[dict] = None
    selected_idea: Optional[dict] = None
    article: Optional[dict] = None
    quality_score: int = 0
    rewrite_count: int = 0
    quality_issues: List[str] = []
    selection_reason: str = ""
    judge_verdict: Optional[dict] = None   # JudgeVerdict model dump
    judge_passed: bool = True
    drift_indicators: List[str] = []
    error: Optional[str] = None
