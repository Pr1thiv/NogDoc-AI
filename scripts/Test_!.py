import pdfplumber
import os

raw_exam = os.listdir("/Users/prithiviraj/PycharmProjects/NogDoc-AI/data/raw/exam")

for i in range(len(raw_exam)):
        file_name = os.path.join("/Users/prithiviraj/PycharmProjects/NogDoc-AI/data/raw/exam",raw_exam[i])

        if ".pdf" in file_name:
            text = pdfplumber.open(file_name)
            with pdfplumber.open(file_name) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    print(text)

        else:
            print("Not a pdf")
