from typing import Any

from llama_index.core.node_parser import SentenceSplitter


def chunk_documents(
    page_docs: list[dict[str, Any]],
    chunk_size: int = 500,
    chunk_overlap: int = 50,
) -> list[dict[str, Any]]:
    """Split page documents into ~500-token chunks with ~10% overlap and standardized metadata."""
    splitter = SentenceSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    chunks: list[dict[str, Any]] = []

    for doc in page_docs:
        meta = doc["metadata"]
        source = meta["source"]
        page = meta["page"]

        split_texts = splitter.split_text(doc["text"])

        for idx, chunk_text in enumerate(split_texts):
            chunk_id = f"{source}::p{page}::c{idx}"
            chunks.append(
                {
                    "text": chunk_text,
                    "metadata": {
                        "source": source,
                        "page": page,
                        "chunk_id": chunk_id,
                    },
                }
            )

    return chunks


if __name__ == "__main__":
    from src.ingestion.loader import load_directory
    from src.ingestion.preprocessor import clean_elements, group_by_page

    raw_records = load_directory("data/raw")
    cleaned_records = clean_elements(raw_records)
    page_docs = group_by_page(cleaned_records)
    chunks = chunk_documents(page_docs)

    print(f"Total chunks created: {len(chunks)}\n")

    for i, chunk in enumerate(chunks[:20], start=1):
        meta = chunk["metadata"]
        preview = chunk["text"].replace("\n", " ")[:180]
        print(f"--- Chunk {i:02d} | {meta['chunk_id']} ({len(chunk['text'])} chars) ---")
        print(preview)
        print()
