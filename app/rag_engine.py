from functools import lru_cache

from langchain_ollama import ChatOllama

from app.prompt_engineering import build_prompt

RETRIEVAL_K = 3


@lru_cache(maxsize=1)
def get_llm():
    return ChatOllama(model="mistral", temperature=0.2)


def ask_question(vectordb, question: str) -> dict:
    docs = vectordb.similarity_search(question, k=RETRIEVAL_K)
    context = "\n\n".join(doc.page_content for doc in docs)
    prompt = build_prompt(context, question)
    response = get_llm().invoke(prompt)

    return {
        "question": question,
        "answer": response.content,
        "sources": context,
    }
