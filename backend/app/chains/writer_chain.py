from datetime import datetime
from typing import List, Optional
from langchain_core.language_models.chat_models import BaseChatModel
from app.schemas.writer import GeneratedBlog
from app.prompts.writer_prompt import WRITER_SYSTEM, build_writer_prompt


async def run_writer(
    extractor_data: dict,
    blog_idea: dict,
    llm: BaseChatModel,
    provider: str,
    model: str,
    feedback: Optional[List[str]] = None,
) -> GeneratedBlog:
    prompt_text = build_writer_prompt(extractor_data, blog_idea, feedback)

    structured_llm = llm.with_structured_output(GeneratedBlog)
    article: GeneratedBlog = await structured_llm.ainvoke([
        ("system", WRITER_SYSTEM),
        ("human", prompt_text),
    ])

    article.generated_at = datetime.now().isoformat()
    article.provider_used = provider
    article.model_used = model
    return article
