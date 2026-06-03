from fastapi import APIRouter
from app.schemas.architect import ArchitectRequest, ArchitectResponse
from app.core.llm import get_llm
from app.chains.architect_chain import run_architect

router = APIRouter()


@router.post("/architect", response_model=ArchitectResponse)
async def architect(request: ArchitectRequest):
    try:
        llm, provider, model = get_llm(request.llm_mode, request.api_key)
        result, search_used = await run_architect(
            request.extractor_output,
            request.user_keywords,
            llm,
            provider,
            model,
        )
        return ArchitectResponse(status="success", data=result, competitor_search_used=search_used)
    except Exception as e:
        return ArchitectResponse(status="error", error=str(e))
