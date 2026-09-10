from typing import Dict

import pypdfium2 as pdfium
from PIL import Image
import pathlib
import pandas as pd

Dir = pathlib.Path(__file__).resolve().parent.parent
Data_Dir = Dir / "data" / "raw" / "lecture"

def analyse_file(file_path: pathlib.Path) -> Dict:

    ext = file_path.suffix.lower()
    if ext == ".pdf":
        # As error handling if there is more than 10,00 files which it could give C++ engine some tough times
        with pdfium.PdfDocument(file_path) as pdf:
            total_pages = len(pdf)

            # char count which is useful for finding ou the average
            total_char = 0
            for page in pdf:
                text = page.get_textpage()
                total_char += text.count_chars()

            avg_char = total_char / total_pages

            if avg_char > 50:
                doc_type = "native_text"
            else:
                doc_type = "scanned_pdf"

            return {
                "file_name": file_path.name,
                "file_type": ext,
                "pages": total_pages,
                "total_chars": total_char,
                "avg_char": round(avg_char, 1),
                "doc_type": doc_type,
                "recommend_pipeline": "docling" if doc_type == "native_text" else "ocr",
            }

    elif ext in [".jpg", ".jpeg", ".png"]:
        with Image.open(file_path) as img:
            return {
                "file_name": file_path.name,
                "file_type": ext,
                "pages": 1,
                "total_chars": 0,
                "avg_char": 0.0,
                "doc_type": "handwritten_image",
                "recommend_pipeline": "ocr"
            }

    else:
        return {
            "file_name": file_path.name,
            "file_type": ext,
            "pages": 0,
            "total_chars": 0,
            "avg_char": 0.0,
            "doc_type": "unsupported_file",
            "recommend_pipeline": "none"
        }


if __name__ == "__main__":

    dir = pathlib.Path(__file__).resolve().parent.parent
    raw_dir = dir / "data" / "raw"

    all_results = []
    pdf_dir = [raw_dir / "exam", raw_dir / "lecture", raw_dir / "handwritten"]

    for folder in pdf_dir:
        print(f"Scanning {folder.name}")

        for file in folder.iterdir():
            if file.is_file():
                res = analyse_file(file)
                res["folder"] = folder.name
                all_results.append(res)

                print(f"{res['file_name']} | Pages: {res['pages']} | Avg chars: {res['avg_char']} | {res['doc_type']}")

    # clean result without the gitkeep files and stuff

    clean_results = []

    for x in all_results:
        if x['doc_type'] != "unsupported_file":
            clean_results.append(x)

    df = pd.DataFrame(clean_results)

    print(df.head())


    csv = dir / "data" / "processed" / "document_inventory.csv"
    df.to_csv(csv, index=False)
    print(f"\n Saved to {csv}")