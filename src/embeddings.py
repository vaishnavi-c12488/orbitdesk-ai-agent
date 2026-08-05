from sentence_transformers import SentenceTransformer

# Load the embedding model once
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(documents):
    """
    Convert each document into an embedding.
    """

    embeddings = []

    for document in documents:

        vector = embedding_model.encode(document["content"])

        embeddings.append(vector)

    return embeddings

if __name__ == "__main__":
    sample_documents = [
        {
            "filename": "test.md",
            "content": "Analysts can create dashboards but cannot create API credentials."
        }
    ]

    embeddings = create_embeddings(sample_documents)

    print("Number of embeddings:", len(embeddings))
    print("Embedding dimension:", len(embeddings[0]))
    print("First 10 values:", embeddings[0][:10])