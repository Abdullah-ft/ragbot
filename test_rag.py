# test_rag.py
from rag import ask

print("RAG test ready. Type 'exit' to quit.\n")

while True:
    q = input("Question: ").strip()
    if q.lower() in {"exit", "quit", "q"}:
        break
    if not q:
        continue

    result = ask(q)

    print("\n=== ANSWER ===")
    print(result["answer"])

    print("\n=== SOURCES ===")
    if not result["sources"]:
        print("No sources.")
    for i, d in enumerate(result["sources"], 1):
        page = d.metadata.get("page", -1) + 1
        print(f"#{i} | Page {page} | {d.page_content[:120]!r}...")

    print("\n" + "=" * 60 + "\n")