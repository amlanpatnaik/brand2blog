from pydantic import BaseModel, Field
from typing import List, Optional
from .common import LLMSelection


class BlogSection(BaseModel):
    heading: str
    level: int = 2
    content: str


class FAQItem(BaseModel):
    question: str
    answer: str


class SEOAEOScore(BaseModel):
    overall_score: int = Field(ge=0, le=100)
    issues: List[str] = Field(default_factory=list)


class GeneratedBlog(BaseModel):
    title: str
    slug: str
    meta_title: str
    meta_description: str
    primary_keyword: str
    secondary_keywords: List[str] = Field(default_factory=list)
    hook: str
    intro: str
    sections: List[BlogSection] = Field(default_factory=list)
    faq: List[FAQItem] = Field(default_factory=list)
    conclusion: str
    cta: str
    internal_link_suggestions: List[str] = Field(default_factory=list)
    external_reference_suggestions: List[str] = Field(default_factory=list)
    image_prompt_suggestions: List[str] = Field(default_factory=list)
    schema_suggestions: List[str] = Field(default_factory=list)
    markdown: str = ""
    generated_at: str = ""
    provider_used: str = ""
    model_used: str = ""
    seo_aeo_score: Optional[SEOAEOScore] = None


class WriterRequest(LLMSelection):
    extractor_output: dict
    selected_idea: dict


class WriterResponse(BaseModel):
    status: str
    data: Optional[GeneratedBlog] = None
    quality_score: int = 0
    rewrite_count: int = 0
    quality_issues: List[str] = Field(default_factory=list)
    error: Optional[str] = None
