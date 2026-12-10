import re
from collections import defaultdict
from typing import Any

SKIP_ELEMENT_TYPES = {"Header", "Footer"}
TOC_DOT_LEADER_RE = re.compile(r"\.{4,}")


def is_toc_element(text: str) -> bool:
    """Return True if the text looks like a Table of Contents heading or entry."""
    if text.strip().lower() == "table of contents":
        return True
    if TOC_DOT_LEADER_RE.search(text):
        return True
    return False


def normalize_text(text: str) -> str:
    """Collapse extra whitespace and strip leading/trailing spaces."""
    return re.sub(r"\s+", " ", text).strip()


def clean_elements(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Filter out headers, footers, and TOC entries, then normalize text."""
    cleaned: list[dict[str, Any]] = []

    for rec in records:
        if rec["element_type"] in SKIP_ELEMENT_TYPES:
            continue

        text = normalize_text(rec["text"])
        if not text or is_toc_element(text):
            continue

        cleaned.append(
            {
                "text": text,
                "element_type": rec["element_type"],
                "metadata": rec["metadata"],
            }
        )

    return cleaned


def group_by_page(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Combine cleaned elements from the same (source, page) into one page record."""
    pages: dict[tuple[str, int], list[str]] = defaultdict(list)
    meta_by_key: dict[tuple[str, int], dict[str, Any]] = {}

    for rec in records:
        meta = rec["metadata"]
        key = (meta["source"], meta["page"])
        pages[key].append(rec["text"])
        meta_by_key[key] = meta

    grouped: list[dict[str, Any]] = []
    for key, texts in pages.items():
        grouped.append(
            {
                "text": "\n\n".join(texts),
                "metadata": meta_by_key[key],
            }
        )

    return grouped


if __name__ == "__main__":
    from src.ingestion.loader import load_directory

    raw_records = load_directory("data/raw")
    cleaned_records = clean_elements(raw_records)
    page_docs = group_by_page(cleaned_records)

    print(f"Raw elements:     {len(raw_records)}")
    print(f"Cleaned elements: {len(cleaned_records)}")
    print(f"Removed:          {len(raw_records) - len(cleaned_records)}")
    print(f"Page documents:   {len(page_docs)}")

    print("\nSample cleaned page (first HR policy content page):")
    for doc in page_docs:
        if doc["metadata"]["source"].startswith("HR Policies") and doc["metadata"]["page"] >= 7:
            print(f"[{doc['metadata']['source']} | p.{doc['metadata']['page']}]")
            print(doc["text"])
            break
