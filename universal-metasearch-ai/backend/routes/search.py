from fastapi import APIRouter, HTTPException
from core import search_manager
from typing import List, Dict, Any

router = APIRouter()

@router.get("/search", response_model=List[Dict[str, Any]])
def search_route(query: str, category: str):
    """
    API endpoint to perform a meta-search.
    """
    if not query or not category:
        raise HTTPException(status_code=400, detail="Query and category are required.")

    try:
        results = search_manager.run_search(query, category)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))