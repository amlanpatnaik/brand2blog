from datetime import date
from typing import List, Tuple
from pydantic import BaseModel
from langchain_core.language_models.chat_models import BaseChatModel


class BestIdeaSelection(BaseModel):
    selected_id: str
    reason: str


async def select_best_idea(
    ideas: List[dict],
    brand_context: dict,
    llm: BaseChatModel,
) -> Tuple[dict, str]:
    """Pick the single best blog idea based on timeliness, ranking potential, and brand fit."""
    today = date.today().isoformat()
    brand_name = brand_context.get("brand_name", "the brand")
    niche = brand_context.get("niche", "")

    ideas_text = "\n".join(
        f"ID: {idea['id']}\n"
        f"Title: {idea['title']}\n"
        f"Keyword: {idea['primary_keyword']}\n"
        f"Angle: {idea['angle']}\n"
        f"Why it can rank: {idea['why_it_can_rank']}\n"
        f"Funnel: {idea['funnel_stage']} | Intent: {idea['search_intent']}\n"
        for idea in ideas
    )

    prompt = f"""You are selecting the single best blog idea to publish RIGHT NOW for {brand_name} (niche: {niche}).

Today's date: {today}

Evaluate each idea on:
1. Seasonal/time relevance — how timely is it for the next 4 weeks from today?
2. Ranking feasibility — realistic chance to rank given the angle and keyword specificity.
3. AEO potential — likely to be cited verbatim by AI answer engines (ChatGPT, Perplexity, Gemini).
4. Brand authenticity — how naturally does the brand's voice and differentiators fit this angle?

Ideas to evaluate:
{ideas_text}

Pick the ONE idea that maximises all four criteria right now. Return its id and a concise 1-2 sentence reason.
"""

    structured_llm = llm.with_structured_output(BestIdeaSelection)
    result: BestIdeaSelection = await structured_llm.ainvoke([("human", prompt)])

    # Fallback to first idea if LLM returns an unknown id
    selected = next((i for i in ideas if i["id"] == result.selected_id), ideas[0])
    return selected, result.reason
