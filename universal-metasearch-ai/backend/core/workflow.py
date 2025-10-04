from core import search_manager, summarizer
from database import db
import os
import json
from datetime import datetime

# Define a directory to store workflow reports
REPORTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)

def run_basic_workflow(query: str, category: str):
    """
    Executes a simple, hardcoded OSINT workflow:
    1. Runs a search for the given query and category.
    2. Generates an AI summary of the search results.
    3. Saves the results and summary to a JSON report.

    Returns the path to the generated report.
    """
    print(f"Starting workflow for query: '{query}' in category: '{category}'")

    # Step 1: Run the search
    print("Step 1: Running search...")
    search_results = search_manager.run_search(query, category)
    if not search_results:
        print("Workflow ended: No search results found.")
        return None
    print(f"Found {len(search_results)} results.")

    # Step 2: Generate a summary of the results
    print("Step 2: Generating AI summary...")
    summary = summarizer.get_summary_for_results(search_results)
    print("Summary generated.")

    # Step 3: Save the results and summary to a report
    print("Step 3: Saving report...")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_filename = f"report_{query.replace(' ', '_')}_{timestamp}.json"
    report_path = os.path.join(REPORTS_DIR, report_filename)

    report_data = {
        "workflow_details": {
            "query": query,
            "category": category,
            "timestamp": timestamp,
        },
        "ai_summary": summary,
        "raw_results": search_results
    }

    with open(report_path, 'w') as f:
        json.dump(report_data, f, indent=2)

    print(f"Workflow complete. Report saved to: {report_path}")

    return report_path