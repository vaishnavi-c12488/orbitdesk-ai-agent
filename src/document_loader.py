from pathlib import Path
import json
DATA_DIR = Path("data")
KNOWLEDGE_BASE_DIR = DATA_DIR / "knowledge_base"

def load_knowledge_base():
    """
    Load all markdown files from the knowledge base.
    """

    documents = []

    for file in KNOWLEDGE_BASE_DIR.glob("*.md"):

        with open(file, "r", encoding="utf-8") as f:

            documents.append(
                {
                    "filename": file.name,
                    "content": f.read()
                }
            )

    return documents


if __name__ == "__main__":

    docs = load_knowledge_base()

    print(f"Loaded {len(docs)} documents")

    for doc in docs:
        print(doc["filename"])