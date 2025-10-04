from fastapi import APIRouter, HTTPException
from typing import Dict, List, Any
from core import engine_manager

router = APIRouter()

@router.get("/engines", response_model=Dict[str, List[Dict[str, Any]]])
def get_all_engines_route():
    """API endpoint to get all search engines."""
    return engine_manager.get_all_engines()

@router.get("/engines/{category}", response_model=List[Dict[str, Any]])
def get_engines_by_category_route(category: str):
    """API endpoint to get all search engines for a specific category."""
    engines = engine_manager.get_engines_by_category(category)
    if not engines:
        raise HTTPException(status_code=404, detail=f"Category '{category}' not found.")
    return engines

@router.post("/engines/{category}", response_model=Dict[str, List[Dict[str, Any]]])
def add_engine_route(category: str, engine_data: Dict[str, Any]):
    """API endpoint to add a new search engine."""
    return engine_manager.add_engine(category, engine_data)

@router.put("/engines/{category}/{engine_name}", response_model=Dict[str, List[Dict[str, Any]]])
def update_engine_route(category: str, engine_name: str, engine_data: Dict[str, Any]):
    """API endpoint to update a search engine."""
    return engine_manager.update_engine(category, engine_name, engine_data)

@router.delete("/engines/{category}/{engine_name}", response_model=Dict[str, List[Dict[str, Any]]])
def delete_engine_route(category: str, engine_name: str):
    """API endpoint to delete a search engine."""
    return engine_manager.delete_engine(category, engine_name)