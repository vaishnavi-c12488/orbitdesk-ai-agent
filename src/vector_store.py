import faiss
import numpy as np


def create_vector_store(embeddings):
    """
    Create a FAISS index from document embeddings.
    """

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index


if __name__ == "__main__":

    dummy_embeddings = np.random.rand(10, 384).astype("float32")

    index = create_vector_store(dummy_embeddings)

    print("Total vectors stored:", index.ntotal)