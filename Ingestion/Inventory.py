import pypdfium2 as pdfium
import os
import pathlib


Dir = pathlib.Path(__file__).resolve().parent.parent
Data_Dir = Dir / "data" / "raw" / "exam"


#Pdf loop through the data folder without raw folder paths but using pathlib
for pdf_path in Data_Dir.glob("*.pdf"):
    pdf = pdfium.PdfDocument(pdf_path)
    total_pages = len(pdf)

    # character counter = 0
    total_char = 0

    for page in pdf:
        text = page.get_textpage()
        page = text.get_text_range()
        total_char += len(page)

    avg_char = total_char / total_pages

    if avg_char > 50:
        doc_type = "native_text"
    else:
        doc_type = "scanned_pdf"

    print(f"{pdf_path.name} | {total_pages} | {avg_char} | {doc_type}")