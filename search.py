import numpy as np
from sentence_transformers import SentenceTransformer
import faiss


class DocumentSearcher:
    """
    Embedding-based document search using SentenceTransformer + FAISS.
    """

    def __init__(self, documents):

        self.documents = documents

        # Lightweight embedding model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        self.chunks = []
        self.metadata = []

        # Split each document into paragraphs
        for filename, text in documents.items():

            paragraphs = [
                p.strip()
                for p in text.split("\n\n")
                if len(p.strip()) > 20
            ]

            for paragraph in paragraphs:
                self.chunks.append(paragraph)
                self.metadata.append(filename)

        # Generate embeddings
        embeddings = self.model.encode(
            self.chunks,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        self.index = faiss.IndexFlatIP(embeddings.shape[1])
        self.index.add(embeddings.astype(np.float32))

    def search(self, query, top_k=1):

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        scores, indices = self.index.search(
            query_embedding.astype(np.float32),
            top_k
        )

        idx = indices[0][0]
        score = float(scores[0][0])

        if score < 0.30:
            return {
                "found": False,
                "document": None,
                "content": None,
                "score": score
            }

        return {
            "found": True,
            "document": self.metadata[idx],
            "content": self.chunks[idx],
            "score": score
        }


if __name__ == "__main__":

    from pdf_loader import PDFLoader

    loader = PDFLoader()

    docs = loader.load_documents()

    searcher = DocumentSearcher(docs)

    while True:

        question = input("\nQuestion: ")

        if question.lower() == "exit":
            break

        result = searcher.search(question)

        print("\nFound:", result["found"])
        print("Document:", result["document"])
        print("Similarity:", result["score"])
        print("\nContext:\n")
        print(result["content"])