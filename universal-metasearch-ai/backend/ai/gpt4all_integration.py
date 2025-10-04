from gpt4all import GPT4All
from typing import List

# It's recommended to download the model manually and place it in a known directory.
# For now, we'll let the library handle it, but this can be slow on first run.
MODEL_NAME = "all-MiniLM-L6-v2.gguf2.f16.gguf"

def get_model():
    """
    Initializes and returns the GPT4All model.
    Downloads the model on the first run if not found.
    """
    try:
        # It's better to specify a model path to avoid re-downloading
        # For simplicity, we let the library manage it.
        # model_path = os.path.join(os.path.dirname(__file__), "models")
        # os.makedirs(model_path, exist_ok=True)
        model = GPT4All(model_name=MODEL_NAME)
        return model
    except Exception as e:
        print(f"Failed to load GPT4All model: {e}")
        # In a real application, you might want to handle this more gracefully
        # For example, by disabling AI features if the model can't be loaded.
        raise RuntimeError(f"Could not initialize GPT4All model: {e}")


def summarize_text(text: str, model) -> str:
    """
    Generates a summary for a given text using the GPT4All model.
    """
    if not text:
        return "No text provided to summarize."

    prompt = f"""
    Summarize the following text in a concise and informative way.
    Focus on the key points and main ideas.

    Text to summarize:
    ---
    {text}
    ---

    Summary:
    """

    try:
        with model.chat_session():
            response = model.generate(prompt, max_tokens=200) # Limit the summary length
        return response
    except Exception as e:
        return f"An error occurred during summarization: {e}"

def summarize_results(results: List[dict], model) -> str:
    """
    Takes a list of search results and generates a single summary.
    """
    if not results:
        return "No results to summarize."

    # Combine snippets from all results to form a single block of text
    combined_text = "\n\n".join([
        f"Title: {res.get('title', 'N/A')}\nSnippet: {res.get('snippet', 'N/A')}"
        for res in results
    ])

    return summarize_text(combined_text, model)