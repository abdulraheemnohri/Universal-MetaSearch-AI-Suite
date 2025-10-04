from ai import gpt4all_integration
from typing import List, Dict, Any

# Initialize the model when the application starts.
# This can take some time on the first run as the model may need to be downloaded.
print("Initializing AI model... This may take a moment.")
try:
    AI_MODEL = gpt4all_integration.get_model()
    print("AI model initialized successfully.")
except RuntimeError as e:
    print(f"CRITICAL: {e}")
    AI_MODEL = None

def get_summary_for_results(results: List[Dict[str, Any]]) -> str:
    """
    Generates a summary for a list of search results.
    """
    if not AI_MODEL:
        return "AI model is not available. Cannot generate summary."

    if not results:
        return "No results provided to summarize."

    # The gpt4all_integration module handles the logic of combining the results
    # and generating the summary.
    return gpt4all_integration.summarize_results(results, AI_MODEL)