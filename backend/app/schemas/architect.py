from pydantic import BaseModel, Field
from typing import List, Optional
from .common import LLMSelection


class BlogIdea(BaseModel):
    id: str
    title: str
    primary_keyword: str
    secondary_keywords: List[str] = Field(default_factory=list)
    search_intent: str
    funnel_stage: str
    why_it_can_rank: str
    target_audience: str
    angle: str
    outline: List[str] = Field(default_factory=list)
    suggested_cta: str


class ArchitectOutput(BaseModel):
    selected_keywords: List[str] = Field(default_factory=list)
    content_strategy_notes: str
    blog_ideas: List[BlogIdea] = Field(default_factory=list)
    provider_used: str = ""
    model_used: str = ""


class ArchitectRequest(LLMSelection):
    extractor_output: dict
    user_keywords: List[str] = Field(default_factory=list)


class ArchitectResponse(BaseModel):
    status: str
    data: Optional[ArchitectOutput] = None
    competitor_search_used: bool = False
    error: Optional[str] = None
