import os
from PyPDF2 import PdfReader


class PDFLoader:
    def __init__(self, folder_path="docs"):
        self.folder_path = folder_path

    def load_documents(self):
        documents = {}

        for filename in sorted(os.listdir(self.folder_path)):
            if filename.endswith(".pdf"):
                pdf_path = os.path.join(self.folder_path, filename)

                reader = PdfReader(pdf_path)

                text = ""

                for page in reader.pages:
                    page_text = page.extract_text()

                    if page_text:
                        text += page_text + "\n"

                documents[filename] = text

        return documents