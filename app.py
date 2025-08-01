import os
from pdf2image import convert_from_path
import pytesseract
from PIL import Image

# Path setup
input_folder = 'data'
output_folder = 'output'

# Ensure output folder exists
os.makedirs(output_folder, exist_ok=True)

def process_pdfs():
    # List all PDFs in the data folder
    pdf_files = [f for f in os.listdir(input_folder) if f.lower().endswith('.pdf')]

    if not pdf_files:
        print("❌ No PDF files found in the 'data' folder.")
        return

    for pdf_file in pdf_files:
        pdf_path = os.path.join(input_folder, pdf_file)
        print(f"📄 Processing: {pdf_path}")

        try:
            # Convert PDF to images
            images = convert_from_path(pdf_path)

            full_text = ""
            for i, image in enumerate(images):
                text = pytesseract.image_to_string(image)
                full_text += f"\n--- Page {i + 1} ---\n{text}"

            # Save text to file
            output_file = os.path.splitext(pdf_file)[0] + '.txt'
            output_path = os.path.join(output_folder, output_file)

            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(full_text)

            print(f"✅ OCR saved to: {output_path}")
        except Exception as e:
            print(f"⚠️ Error processing {pdf_file}: {e}")

def main():
    print("✅ App is running successfully!")
    process_pdfs()

if __name__ == "__main__":
    main()
