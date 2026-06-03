from pydantic import BaseModel, Field
from typing import Optional, List
from .common import LLMSelection


class SourceSignals(BaseModel):
    page_title: Optional[str] = None
    meta_description: Optional[str] = None
    canonical_url: Optional[str] = None
    h1_tags: List[str] = Field(default_factory=list)
    h2_tags: List[str] = Field(default_factory=list)
    nav_labels: List[str] = Field(default_factory=list)
    has_json_ld: bool = False
    word_count: int = 0
    fetch_status: str = "ok"


class BrandIntelligence(BaseModel):
    """LLM-extracted brand data. Used as structured output schema for the extractor chain."""
    brand_name: str = Field(description="Company or brand name")
    canonical_url: Optional[str] = Field(default=None, description="Clean brand URL from site")
    company_summary: str = Field(description="2-3 sentence description of what the company does")
    value_proposition: str = Field(description="Core value proposition in one sentence")
    offerings: List[str] = Field(default_factory=list, description="Products and services")
    product_or_service_categories: List[str] = Field(default_factory=list, description="Category labels")
    niche: str = Field(description="Short phrase summarizing the niche/category")
    audience: List[str] = Field(default_factory=list, description="Target audience segments")
    brand_voice: str = Field(description="3-6 word description of tone/voice")
    differentiators: List[str] = Field(default_factory=list, description="Key differentiators vs competitors")
    geo_signals: List[str] = Field(default_factory=list, description="Geographic markets/locations")
    trust_signals: List[str] = Field(default_factory=list, description="Awards, certifications, social proof")
    content_themes: List[str] = Field(default_factory=list, description="Key blog/content topics")
    blog_section_summary: Optional[str] = Field(default=None, description="Summary of blog focus")
    blog_post_examples: List[str] = Field(default_factory=list, description="Representative post titles")
    seo_opportunities: List[str] = Field(default_factory=list, description="Identified SEO content gaps")
    keyword_suggestions: List[str] = Field(default_factory=list, description="10 relevant SEO keywords")
    structured_raw_text_summary: str = Field(description="100-word summary of site content focus")


class ExtractorOutput(BrandIntelligence):
    """Complete extractor output including metadata added post-LLM."""
    input_url: str = ""
    source_signals: Optional[SourceSignals] = None
    provider_used: str = ""
    model_used: str = ""
    extracted_at: str = ""


class ExtractorRequest(LLMSelection):
    url: str


class ExtractorResponse(BaseModel):
    status: str
    data: Optional[ExtractorOutput] = None
    error: Optional[str] = None
