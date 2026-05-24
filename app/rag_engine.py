from functools import lru_cache

from langchain_ollama import ChatOllama

from app.config import LLM_NUM_PREDICT, MAX_CONTEXT_CHARS, OLLAMA_MODEL, RETRIEVAL_K
from app.prompt_engineering import build_prompt


@lru_cache(maxsize=1)
def get_llm():
    return ChatOllama(
        model=OLLAMA_MODEL,
        temperature=0.2,
        num_predict=LLM_NUM_PREDICT,
    )


def _trim_context(context: str) -> str:
    if len(context) <= MAX_CONTEXT_CHARS:
        return context
    return context[:MAX_CONTEXT_CHARS] + "\n\n[...]"


def ask_question(vectordb, question: str) -> dict:
    docs = vectordb.similarity_search(question, k=RETRIEVAL_K)
    context = _trim_context("\n\n".join(doc.page_content for doc in docs))
    prompt = build_prompt(context, question)
    response = get_llm().invoke(prompt)

    return {
        "question": question,
        "answer": response.content,
        "sources": context,
    }
