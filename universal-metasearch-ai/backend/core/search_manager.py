from . import engine_manager
from core import collector
from utils.browser_automation import get_driver, perform_search
from typing import List, Dict, Any
import urllib.parse

def run_search(query: str, category: str, batch_size: int = 5) -> List[Dict[str, Any]]:
    """
    Runs a meta-search for a given query and category, and saves the results.
    """
    engines = engine_manager.get_engines_by_category(category)
    enabled_engines = [e for e in engines if e.get("enabled", False)]

    if not enabled_engines:
        return []

    all_results = []
    driver = get_driver()

    # URL-encode the query to handle special characters
    encoded_query = urllib.parse.quote_plus(query)

    try:
        for engine in enabled_engines:
            url = engine["url_template"].format(query=encoded_query)
            print(f"Searching on {engine['name']} with URL: {url}")

            result = perform_search(driver, url)

            # Save the result to the database
            collector.save_result(query=query, engine=engine['name'], result=result)

            all_results.append(result)

            # Basic batching implementation (can be improved)
            if len(all_results) % batch_size == 0:
                print(f"Processed batch of {batch_size}. Pausing briefly...")

    finally:
        driver.quit()

    return all_results