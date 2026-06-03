from datetime import datetime
from langchain_core.language_models.chat_models import BaseChatModel
from app.schemas.extractor import BrandIntelligence, ExtractorOutput, SourceSignals
from app.prompts.extractor_prompt import EXTRACTOR_SYSTEM, build_extractor_prompt
from app.tools.fetch_url import fetch_url


async def run_extractor(url: str, llm: BaseChatModel, provider: str, model: str) -> ExtractorOutput:
    content, source_signals = await fetch_url(url)

    structured_llm = llm.with_structured_output(BrandIntelligence)
    brand: BrandIntelligence = await structured_llm.ainvoke([
        ("system", EXTRACTOR_SYSTEM),
        ("human", build_extractor_prompt(url, content)),
    ])

    return ExtractorOutput(
        **brand.model_dump(),
        input_url=url,
        source_signals=source_signals,
        provider_used=provider,
        model_used=model,
        extracted_at=datetime.now().isoformat(),
    )
