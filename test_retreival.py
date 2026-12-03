from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

INDEX_DIR = "faiss_index"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"  # same as indexing!
K = 3  # experiment: 1, 3, 5

# Load DB + embeddings
embeddings = HuggingFaceEmbeddings(
    model_name=EMBED_MODEL,
    encode_kwargs={"normalize_embeddings": True},
)
db = FAISS.load_local(INDEX_DIR, embeddings, allow_dangerous_deserialization=True)

# Retriever
retriever = db.as_retriever(search_type="similarity", search_kwargs={"k": K})
print(f"Retriever ready (k={K}). Type 'exit' to quit.\n")

while True:
    q = input("Question: ").strip()
    if q.lower() in {"exit", "quit", "q"}:
        break
    if not q:
        continue

    results = db.similarity_search_with_score(q, k=K)

    print(f"\nRetrieved {len(results)} chunks:\n")
    for i, (d, s) in enumerate(results, 1):
        page = d.metadata.get("page", -1) + 1
        print(f"--- #{i} | Page {page} | score={s:.4f} ---")
        print(d.page_content[:300])
        print()
    print("=" * 60 + "\n")