import re
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

PDF_PATH = "data/feature_engineering.pdf"
HEADER = r"AI18 \| EDA Revision Session \| Sagar Chhabriya"

# 1. Load PDF (1 Document per page)
pages = PyPDFLoader(PDF_PATH).load()
print(f"Pages loaded: {len(pages)}")
print(f"Raw metadata p0: {pages[0].metadata}")

# 2. Clean repeated header (noise on every page)
for p in pages:
    p.page_content = re.sub(HEADER, "", p.page_content).strip()
total_chars = sum(len(p.page_content) for p in pages)
print(f"Total chars after cleaning: {total_chars}")
print(f"Avg chars/page: {total_chars // len(pages)}\n")


def make_chunks(size, overlap):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
        add_start_index=True,
    )
    return splitter.split_documents(pages)


# 3. Experiment
print("=== EXPERIMENT ===")
print(f"{'size':<6}{'overlap':<9}{'chunks':<8}{'avg_len':<9}{'tiny(<100)':<11}")
for size, overlap in [(200, 20), (300, 50), (500, 50), (600, 100), (800, 100), (1000, 150), (1500, 200)]:
    c = make_chunks(size, overlap)
    avg = sum(len(x.page_content) for x in c) / len(c)
    tiny = sum(1 for x in c if len(x.page_content) < 100)
    print(f"{size:<6}{overlap:<9}{len(c):<8}{avg:<9.0f}{tiny:<11}")

# 4. Final config
CHUNK_SIZE = 600
CHUNK_OVERLAP = 100
chunks = make_chunks(CHUNK_SIZE, CHUNK_OVERLAP)

print(f"\n=== FINAL: size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP} ===")
print(f"Pages : {len(pages)}")
print(f"Chunks: {len(chunks)}")

# 5. Sample chunks + metadata
for i in [0, 1, len(chunks) // 2, len(chunks) - 1]:
    c = chunks[i]
    print(f"\n--- Chunk {i} | PDF page {c.metadata['page'] + 1} ---")
    print(f"Length  : {len(c.page_content)}")
    print(f"Metadata: {c.metadata}")
    print(f"Content :\n{c.page_content}")

# 6. Overlap check (same page only)
print("\n=== OVERLAP CHECK ===")
for i in range(len(chunks) - 1):
    a, b = chunks[i], chunks[i + 1]
    if a.metadata["page"] == b.metadata["page"]:
        print(f"Chunk {i} END   : {a.page_content[-80:]!r}")
        print(f"Chunk {i+1} START: {b.page_content[:80]!r}")
        break

# 7. Page -> chunks relationship
print("\n=== CHUNKS PER PDF PAGE ===")
per_page = {}
for c in chunks:
    pg = c.metadata["page"] + 1
    per_page[pg] = per_page.get(pg, 0) + 1
for pg in sorted(per_page):
    print(f"Page {pg:>2}: {per_page[pg]} chunk(s)")

# 8. Sanity: header gone? any tiny chunks?
print("\nHeader leftovers:", sum("Sagar Chhabriya" in c.page_content for c in chunks))
print("Tiny chunks (<100 chars):")
for i, c in enumerate(chunks):
    if len(c.page_content) < 100:
        print(f"  chunk {i} (page {c.metadata['page'] + 1}): {c.page_content!r}")

print("\nMetadata keys:", list(chunks[0].metadata.keys()))