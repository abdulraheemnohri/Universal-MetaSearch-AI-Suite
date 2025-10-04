from fastapi import APIRouter, HTTPException
from core import summarizer
from typing import List, Dict, Any
from pydantic import BaseModel

router = APIRouter()

class SearchResult(BaseModel):
    title: str
    url: str
    snippet: str

class SummarizeRequest(BaseModel):
    results: List[SearchResult]

@router.post("/ai/summarize", response_model=Dict[str, str])
def summarize_route(request: SummarizeRequest):
    """
    API endpoint to generate a summary for a list of search results.
    """
    try:
        # Convert Pydantic models to dicts for the summarizer
        results_as_dicts = [r.dict() for r in request.results]
        summary = summarizer.get_summary_for_results(results_as_dicts)
        return {"summary": summary}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))