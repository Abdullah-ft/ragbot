import re
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

PDF_PATH = "E:\\Cohort-19\\ragbot\\data\\feature_engineering.pdf"
INDEX_DIR = "faiss_index"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
HEADER = r"AI18 \| EDA Revision Session \| Sagar Chhabriya"
CHUNK_SIZE = 600
CHUNK_OVERLAP = 100


def main():
    # 1. Load PDF
    pages = PyPDFLoader(PDF_PATH).load()
    print(f"Pages loaded: {len(pages)}")

    # clean repeated header
    for p in pages:
        p.page_content = re.sub(HEADER, "", p.page_content).strip()

    # 2. Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
        add_start_index=True,
    )
    chunks = splitter.split_documents(pages)
    chunks = [c for c in chunks if c.page_content.strip()]  # drop empties
    print(f"Chunks created: {len(chunks)}")

    # 3. Embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBED_MODEL,
        encode_kwargs={"normalize_embeddings": True},
    )

    # 4 + 5. Embed all chunks + build FAISS
    vectorstore = FAISS.from_documents(chunks, embeddings)

    # 6. Save locally
    vectorstore.save_local(INDEX_DIR)
    print(f"Saved to '{INDEX_DIR}/' (index.faiss + index.pkl)")


if __name__ == "__main__":
    main()