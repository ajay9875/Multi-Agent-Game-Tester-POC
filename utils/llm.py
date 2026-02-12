from langchain_community.llms import Ollama

def get_llm(model_name="llama3"):
    """Returns an initialized Ollama instance."""
    return Ollama(model=model_name)