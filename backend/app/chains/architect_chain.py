from typing import List, Optional
from langchain_core.language_models.chat_models import BaseChatModel
from app.schemas.architect import ArchitectOutput
from app.prompts.architect_prompt import ARCHITECT_SYSTEM, build_architect_prompt
from app.tools.web_search import search_competitors


async def run_architect(
    extractor_data: dict,
    user_keywords: List[str],
    llm: BaseChatModel,
    provider: str,
    model: str,
) -> tuple[ArchitectOutput, bool]:
    """Returns (ArchitectOutput, competitor_search_used)."""
    brand_name = extractor_data.get("brand_name", "")
    niche = extractor_data.get("niche", "")

    existing_keywords = extractor_data.get("keyword_suggestions", [])
    combined_keywords = list(dict.fromkeys(user_keywords + existing_keywords))[:15]

    competitor_insights = await search_competitors(brand_name, niche)
    search_used = bool(competitor_insights)

    prompt_text = build_architect_prompt(extractor_data, combined_keywords, competitor_insights or None)

    structured_llm = llm.with_structured_output(ArchitectOutput)
    result: ArchitectOutput = await structured_llm.ainvoke([
        ("system", ARCHITECT_SYSTEM),
        ("human", prompt_text),
    ])

    result.provider_used = provider
    result.model_used = model
    return result, search_used
