import json
from typing import Dict, List, Any
import os

# Correctly locate the engines.json file relative to this script
ENGINES_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engines.json")


def get_all_engines() -> Dict[str, List[Dict[str, Any]]]:
    """Reads all search engines from the configuration file."""
    try:
        with open(ENGINES_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def get_engines_by_category(category: str) -> List[Dict[str, Any]]:
    """Gets all search engines for a specific category."""
    engines = get_all_engines()
    return engines.get(category, [])

def add_engine(category: str, engine_data: Dict[str, Any]) -> Dict[str, List[Dict[str, Any]]]:
    """Adds a new search engine to a category."""
    engines = get_all_engines()
    if category not in engines:
        engines[category] = []
    engines[category].append(engine_data)

    with open(ENGINES_FILE, "w") as f:
        json.dump(engines, f, indent=2)
    return engines

def update_engine(category: str, engine_name: str, engine_data: Dict[str, Any]) -> Dict[str, List[Dict[str, Any]]]:
    """Updates an existing search engine in a category."""
    engines = get_all_engines()
    if category in engines:
        for i, engine in enumerate(engines[category]):
            if engine.get("name") == engine_name:
                engines[category][i] = engine_data
                break

    with open(ENGINES_FILE, "w") as f:
        json.dump(engines, f, indent=2)
    return engines

def delete_engine(category: str, engine_name: str) -> Dict[str, List[Dict[str, Any]]]:
    """Deletes a search engine from a category."""
    engines = get_all_engines()
    if category in engines:
        engines[category] = [engine for engine in engines[category] if engine.get("name") != engine_name]

    with open(ENGINES_FILE, "w") as f:
        json.dump(engines, f, indent=2)
    return engines