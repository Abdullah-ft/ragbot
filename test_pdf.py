from langchain_community.document_loaders import PyPDFLoader

# PDF file path
pdf_path = r"E:\Cohort-19\ragbot\data\feature_engineering.pdf"

# Load PDF
loader = PyPDFLoader(pdf_path)
pages = loader.load()

# Count pages
print(f"Total Pages: {len(pages)}")

# Extract text
full_text = "\n".join(page.page_content for page in pages)

# Display sample text
print("\nExtracted Text Sample:")
print(full_text[:1000])

# Verify extraction
if full_text.strip():
    print("\nPDF Reading Successful!")
else:
    print("\nPDF Reading Failed: No text extracted.")