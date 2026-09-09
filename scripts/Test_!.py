import pdfplumber
import os
import pandas as pd

raw_exam = os.listdir("/Users/prithiviraj/PycharmProjects/NogDoc-AI/data/raw/exam")

rows = []
for i in range(len(raw_exam)):


        file_name = os.path.join("/Users/prithiviraj/PycharmProjects/NogDoc-AI/data/raw/exam",raw_exam[i])

        if ".pdf" in file_name:
            char = 0
            Val = False

            with pdfplumber.open(file_name) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    if text is None or text == "":
                        Val = True
                    else:
                        char = char + len(text)

            pages = len(pdf.pages)
            row = {"filename": raw_exam[i], "num_pages": pages, "total_char": char, "Likely_scanned": Val}
            rows.append(row)

        else:
            print("Not a pdf")
