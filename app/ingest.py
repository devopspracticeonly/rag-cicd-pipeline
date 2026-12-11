
import hashlib
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.rag import store

DATA_DIR = Path("data")

SUPPORTED_EXTENSIONS = {
    ".txt", ".md", ".py", ".yaml", ".yml",
    ".tf", ".json", ".sh", ".csv", ".java",
    ".js", ".html", ".xml", ".go", ".groovy",
    ".sql", ".toml", ".ini", ".cfg", ".log"
}

SUPPORTED_FILENAMES = {
    "Dockerfile",
    "Jenkinsfile",
    "Makefile"
}

EXCLUDED_FOLDERS = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    ".terraform",
    "build",
    "dist"
}

EXCLUDED_FILES = {
    ".env",
    "credentials.json",
    "secrets.yaml",
    "secrets.yml",
    "terraform.tfvars"
}


def ingest():

    db = store()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=80
    )

    docs = []

    for path in sorted(DATA_DIR.rglob("*")):

        if not path.is_file() or path.is_symlink():
            continue

        if any(part in EXCLUDED_FOLDERS for part in path.parts):
            continue

        if any(
            part.startswith(".")
            for part in path.relative_to(DATA_DIR).parts
        ):
            continue

        if path.name.lower() in EXCLUDED_FILES:
            continue

        if (
            path.suffix.lower() not in SUPPORTED_EXTENSIONS
            and path.name not in SUPPORTED_FILENAMES
        ):
            continue

        content = path.read_text(
            encoding="utf-8",
            errors="replace"
        )

        if not content.strip():
            continue

        source = path.relative_to(DATA_DIR).as_posix()

        print(f"Processing: {source}")

        docs.extend(
            splitter.create_documents(
                [content],
                [{"source": source}]
            )
        )

    if not docs:
        raise RuntimeError("No source documents found")

    ids = [
        hashlib.sha256(
            f'{d.metadata["source"]}:{i}:{d.page_content}'.encode()
        ).hexdigest()
        for i, d in enumerate(docs)
    ]

    db.add_documents(docs, ids=ids)

    stale = set(db.get()["ids"]) - set(ids)

    if stale:
        db.delete(ids=list(stale))
        print(f"Removed {len(stale)} stale chunks")

    print(f"Successfully indexed {len(docs)} chunks")


if __name__ == "__main__":
    ingest()
