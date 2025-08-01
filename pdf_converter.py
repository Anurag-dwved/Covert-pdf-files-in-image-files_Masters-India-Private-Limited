from pdf2image import convert_from_path

def convert_pdf_to_images(pdf_path, dpi=300):
    images = convert_from_path(pdf_path, dpi=dpi)
    image_paths = []
    for i, img in enumerate(images):
        path = f"data/invoices/invoice_page_{i+1}.png"
        img.save(path, "PNG")
        image_paths.append(path)
    return image_paths
