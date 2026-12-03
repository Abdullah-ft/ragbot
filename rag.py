import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

INDEX_DIR = "faiss_index"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"  # same as indexing
LLM_MODEL = "openai/gpt-oss-20b"
K = 4
MAX_SCORE = 1.2  # drop weak chunks (L2 distance, lower = better)

SYSTEM_PROMPT = """You are RAGBot, an assistant that answers questions about feature engineering and EDA.

Rules:
- Answer ONLY using the provided context.
- If the context does not contain the answer, say exactly: "I could not find this in the provided document."
- Do not invent facts or use outside knowledge.
- Be clear and concise. Use bullet points when listing items.
- Use conversation history ONLY to understand follow-up questions (it, that, they). Facts must still come from the context.
"""

# Load once at import (no rebuild per question)
_embeddings = HuggingFaceEmbeddings(
    model_name=EMBED_MODEL,
    encode_kwargs={"normalize_embeddings": True},
)
_db = FAISS.load_local(INDEX_DIR, _embeddings, allow_dangerous_deserialization=True)
_llm = ChatGroq(model=LLM_MODEL, temperature=0)


def retrieve(question: str, k: int = K):
    """Return list of (Document, score), weak matches removed."""
    results = _db.similarity_search_with_score(question, k=k)
    return [(d, s) for d, s in results if s <= MAX_SCORE]


def format_context(results) -> str:
    parts = []
    for d, _ in results:
        page = d.metadata.get("page", -1) + 1
        parts.append(f"[Page {page}]\n{d.page_content}")
    return "\n\n---\n\n".join(parts)

MAX_HISTORY = 6  # last 6 messages = 3 turns


def format_history(history, max_messages: int = MAX_HISTORY) -> str:
    """history = [{'role': 'user'|'assistant', 'content': str}, ...]"""
    if not history:
        return ""
    lines = []
    for m in history[-max_messages:]:
        role = "User" if m["role"] == "user" else "Assistant"
        lines.append(f"{role}: {m['content']}")
    return "\n".join(lines)


def rewrite_question(question: str, history) -> str:
    """Turn follow-up ('Why is it important?') into standalone question for retrieval."""
    if not history:
        return question
    messages = [
        SystemMessage(content=(
            "Rewrite the user's latest question as a standalone question using the chat history. "
            "Resolve pronouns like it, that, they. Do NOT answer it. "
            "Output ONLY the rewritten question. If already standalone, return it unchanged."
        )),
        HumanMessage(content=(
            f"Chat history:\n{format_history(history)}\n\n"
            f"Latest question: {question}\n\nStandalone question:"
        )),
    ]
    rewritten = _llm.invoke(messages).content.strip()
    return rewritten or question

def ask(question: str, history=None) -> dict:
    """Run RAG with memory. Returns {'answer': str, 'sources': [Document, ...]}"""
    history = history or []

    standalone = rewrite_question(question, history)  # fixes retrieval for follow-ups
    results = retrieve(standalone)

    if not results:
        return {
            "answer": "I could not find this in the provided document.",
            "sources": [],
        }

    context = format_context(results)
    hist_text = format_history(history)

    user_content = ""
    if hist_text:
        user_content += f"Conversation history:\n{hist_text}\n\n"
    user_content += f"Context:\n{context}\n\nQuestion: {question}"

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_content),
    ]
    response = _llm.invoke(messages)

    return {
        "answer": response.content,
        "sources": [d for d, _ in results],
    }