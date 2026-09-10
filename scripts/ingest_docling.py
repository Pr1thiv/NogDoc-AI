from docling.document_converter import DocumentConverter
from pathlib import Path
import pandas as pd
#Helps to keep the paths simpler with the paths and easier to have variable rather than the whole path
First_dir = Path(__file__).resolve().parent.parent
Data_Dir = First_dir / "data" / "raw" / "exam"
csv_dir = First_dir / "data" / "processed"

df = pd.read_csv(csv_dir / "document_inventory.csv")



#Ingestion process as to use the input and store all the values from the pdf

def ingest_per_pdf(file_name: str):

    pdf_path = Data_Dir / file_name

    #File handling error if there is an file which is compromised or not real it will exit a error
    if not pdf_path.exists():
        raise FileNotFoundError(f'{pdf_path} does not exist')

    #Initiliase the converter from docling
    converter = DocumentConverter()
    converted = converter.convert(pdf_path)

    #better to save it as Markdown as LLM's are mainly trained on them
    mark_down = converted.document.export_to_markdown()

    print(f"Total Markdown Markdown: {len(mark_down)}")
    print(f"Total Pages: {len(converted.document.pages)}")

    print(mark_down[:500])

if __name__ == "__main__":

    sample_file = "aqa-7517c-wre-jun18.pdf"
    ingest_per_pdf(sample_file)
