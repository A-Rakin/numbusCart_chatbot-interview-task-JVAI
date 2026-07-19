import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class LLMClient:
    """
    Handles communication with the Groq LLM.
    """

    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env file")

        self.client = Groq(api_key=api_key)

        # Fast and free model
        self.model = "llama-3.3-70b-versatile"

    def generate_answer(self, question, context, source_document):
        """
        Generate an answer using the retrieved document.

        Parameters
        ----------
        question : str
            User question
        context : str
            Retrieved document text
        source_document : str
            Name of the retrieved document

        Returns
        -------
        str
            LLM generated answer
        """

        prompt = f"""
You are an AI assistant for NimbusCart.

Answer ONLY using the provided context.

Rules:
1. Do NOT make up information.
2. If the answer is not found in the context, reply:
   "I couldn't find that information in the provided documents."
3. Mention the source document at the end.

Source Document:
{source_document}

Context:
{context}

Question:
{question}

Answer:
"""

        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": "You answer questions strictly from company policy documents."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content.strip()


# -----------------------------
# Testing
# -----------------------------
if __name__ == "__main__":

    from pdf_loader import PDFLoader
    from search import DocumentSearcher

    loader = PDFLoader()
    documents = loader.load_documents()

    searcher = DocumentSearcher(documents)

    llm = LLMClient()

    while True:

        question = input("\nAsk a question (type 'exit' to quit): ")

        if question.lower() == "exit":
            break

        result = searcher.search(question)

        if not result["found"]:

            print("\nI couldn't find that information in the provided documents.\n")
            continue

        answer = llm.generate_answer(
            question=question,
            context=result["content"],
            source_document=result["document"]
        )

        print("\n" + "=" * 80)
        print(answer)
        print("=" * 80)