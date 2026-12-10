from pathlib import Path
from typing import Any

SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".md", ".txt"}


def load_file(file_path: str | Path) -> list[dict[str, Any]]:
    """Load a single document and return structured element dictionaries."""
    path = Path(file_path)
    ext = path.suffix.lower()

    if ext == ".pdf":
        from unstructured.partition.pdf import partition_pdf

        elements = partition_pdf(filename=str(path), strategy="fast")
    elif ext == ".docx":
        from unstructured.partition.docx import partition_docx

        elements = partition_docx(filename=str(path))
    elif ext == ".md":
        from unstructured.partition.md import partition_md

        elements = partition_md(filename=str(path))
    else:
        from unstructured.partition.text import partition_text

        elements = partition_text(filename=str(path))

    records: list[dict[str, Any]] = []
    for element in elements:
        text = str(element).strip()
        if not text:
            continue

        page_number = getattr(element.metadata, "page_number", None) or 1

        records.append(
            {
                "text": text,
                "element_type": type(element).__name__,
                "metadata": {
                    "source": path.name,
                    "file_path": str(path),
                    "page": page_number,
                },
            }
        )

    return records


def load_directory(directory: str | Path) -> list[dict[str, Any]]:
    """Recursively load all supported documents from a directory."""
    root = Path(directory)
    all_records: list[dict[str, Any]] = []

    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            all_records.extend(load_file(path))

    return all_records


if __name__ == "__main__":
    records = load_directory("data/raw")
    print(f"Total elements loaded: {len(records)}")

    by_source: dict[str, int] = {}
    for rec in records:
        src = rec["metadata"]["source"]
        by_source[src] = by_source.get(src, 0) + 1

    for src, count in by_source.items():
        print(f"  - {src}: {count} elements")
