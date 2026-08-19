from datasets import load_dataset
import os

ds = load_dataset("HumynLabs/Handwritten-Computer-Science-Notes-Dataset")

out_dir = "data/raw/handwritten"
os.makedirs(out_dir, exist_ok=True)

for i, example in enumerate(ds["train"]):
    pdf = example["pdf"]  # pdfplumber.pdf.PDF object
    for page_num, page in enumerate(pdf.pages):
        img = page.to_image(resolution=300)
        filename = os.path.join(out_dir, f"handwritten_{i:02d}_p{page_num}.jpg")
        img.save(filename)
        print("Saved:", filename)

print("Done. Total files in", out_dir, ":", len(os.listdir(out_dir)))
