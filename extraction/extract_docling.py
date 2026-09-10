from docling.document_converter import DocumentConverter
from pathlib import Path
import pandas as pd
from pandas._libs import index

#Helps to keep the paths simpler with the paths and easier to have variable rather than the whole path
First_dir = Path(__file__).resolve().parent.parent
Data_Dir = First_dir / "data" / "raw" / "exam"
csv_dir = First_dir / "data" / "processed"
output_path = First_dir / "data" / "processed" / "extracted"

df = pd.read_csv(csv_dir / "document_inventory.csv")
docling_df = df[df["recommend_pipeline"] == 'docling']
row = docling_df.iloc[0]

verified_path = First_dir / "data" / "raw" / row["folder"] / row["file_name"]

converter = DocumentConverter()
converted = converter.convert(verified_path)

md = converted.document.export_to_markdown()

print(md[:500])
file_naming = verified_path.stem + ".md"

full_output_file = output_path / file_naming

full_output_file.write_text(md, encoding="utf-8")
print(f"\n Saved to {full_output_file}")