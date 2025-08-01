from tkinter import Tk
from tkinter.filedialog import askopenfilename
from PIL import Image
import pytesseract

# 👉 ADD THIS LINE JUST AFTER IMPORTING pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Hide tkinter root window
Tk().withdraw()

# Show file chooser dialog
file_path = askopenfilename(title="Select an Image", filetypes=[
    ("Image files", "*.jpg *.jpeg *.png *.bmp"),
])

if file_path:
    print(f"Selected file: {file_path}")

    # Load and process image with pytesseract
    image = Image.open(file_path)
    text = pytesseract.image_to_string(image)

    print("\n--- Extracted Text ---")
    print(text)
else:
    print("No file selected.")
