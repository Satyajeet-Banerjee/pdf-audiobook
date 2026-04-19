from pipeline.extractor import extract_text
from pipeline.processor import chunk_text

def run_pipeline(pdf_path):
    print("📄 Extracting text...")
    text = extract_text(pdf_path)

    print("✂️ Processing text...")
    chunks = chunk_text(text)

    return chunks