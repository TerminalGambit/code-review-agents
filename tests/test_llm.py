from src.agents.llm import get_llm


def test_get_llm_returns_chat_ollama():
    llm = get_llm()
    assert llm.model == "mistral"


def test_get_llm_custom_model():
    llm = get_llm(model="llama3")
    assert llm.model == "llama3"
