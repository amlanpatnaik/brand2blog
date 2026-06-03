from fastapi import APIRouter, HTTPException
from app.schemas.extractor import ExtractorRequest, ExtractorResponse
from app.core.llm import get_llm
from app.core.security import validate_url
from app.chains.extractor_chain import run_extractor

router = APIRouter()


@router.post("/extract", response_model=ExtractorResponse)
async def extract(request: ExtractorRequest):
    try:
        validate_url(request.url)
        llm, provider, model = get_llm(request.llm_mode, request.api_key)
        result = await run_extractor(request.url, llm, provider, model)
        return ExtractorResponse(status="success", data=result)
    except HTTPException:
        raise
    except Exception as e:
        return ExtractorResponse(status="error", error=str(e))
