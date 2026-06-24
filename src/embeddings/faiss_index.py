import faiss
import numpy as np


def build_faiss_index(embeddings):
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    embeddings = np.asarray(
        embeddings,
        dtype=np.float32
    )

    index.add(embeddings)

    return index


def search_candidates(
    index,
    query_embedding,
    top_k=10
):
    scores, indices = index.search(
        query_embedding,
        top_k
    )

    return scores, indices