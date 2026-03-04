from langchain_ollama import ChatOllama


def get_llm(
    model: str = "mistral",
    temperature: float = 0.0,
    base_url: str = "http://localhost:11434",
) -> ChatOllama:
    return ChatOllama(model=model, temperature=temperature, base_url=base_url)
