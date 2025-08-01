import os
import json
from utils.pdf_converter import convert_pdf_to_images
from utils.ocr_extractor import extract_text_from_image
from utils.field_parser import extract_fields_from_text

def main():
    input_path = "data/invoices/sample_invoice.pdf"
    print("App is Running :")
    # Convert PDF to images (or use directly if PNG)
    if input_path.endswith(".pdf"):
        image_paths = convert_pdf_to_images(input_path)
    else:
        image_paths = [input_path]

    results = []
    for img_path in image_paths:
        print(f"Processing {img_path}")
        text = extract_text_from_image(img_path)
        fields = extract_fields_from_text(text)
        results.append(fields)

    # Save results
    os.makedirs("data/output", exist_ok=True)
    with open("data/output/invoice_data.json", "w") as f:
        json.dump(results, f, indent=4)
    print("✅ Extraction complete! JSON saved to data/output/invoice_data.json")

if __name__ == "__main__":
    main()
