from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")


def chunk_text(text, chunk_size=500):

    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)

    return chunks


def create_vector_store(chunks):

    embeddings = model.encode(chunks)

    if len(embeddings) == 0:
        raise ValueError("No embeddings created from chunks")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(np.array(embeddings))

    return index, chunks


def retrieve_chunks(query, index, chunks, top_k=4):

    query_embedding = model.encode([query])

    distances, indices = index.search(np.array(query_embedding), top_k)

    retrieved = [chunks[i] for i in indices[0]]

    return "\n".join(retrieved)
