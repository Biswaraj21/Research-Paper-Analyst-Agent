import fitz
from pathlib import Path
from ingestion.cleaner import TextCleaner

class PDFLoader:
    def __init__(self, pdf_dir: str):
        self.pdf_dir = Path(pdf_dir)

    def load_pdfs(self):
        documents = []
        for pdf in self.pdf_dir.glob("*.pdf"):
            doc = fitz.open(pdf)
            full_text=""
            for page_num,page in enumerate(doc):
                text=page.get_text()
                full_text+=text+'\n'
            doc.close()
            clean_text=TextCleaner.clean(full_text)
            documents.append(
                {"filename":pdf.name, "text":clean_text}
            )
        return documents