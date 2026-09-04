import pdfplumber
import os
import pandas as pd

raw_exam = os.listdir("/Users/prithiviraj/PycharmProjects/NogDoc-AI/data/raw/exam")

rows = []
for i in range(len(raw_exam)):


        file_name = os.path.join("/Users/prithiviraj/PycharmProjects/NogDoc-AI/data/raw/exam",raw_exam[i])

        if ".pdf" in file_name:
            text = pdfplumber.open(file_name)

            char = 0
            Val = False

            with pdfplumber.open(file_name) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    if text is None or text == "":
                        Val = True
                    else:
                        char = char + len(text)

            row = {"filename": file_name, "num_pages": len(pdf.pages), "total_char": char, "Likely_scanned": Val}
            rows.append(row)



        else:
            print("Not a pdf")


        print(row)