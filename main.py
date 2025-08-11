from PyPDF2 import PdfReader, PdfWriter

def extract_pages(
        input_pdf_path
        , output_pdf_path
        , page_numbers
        ):
    """
    Extracts specified pages from a PDF and saves them as a new PDF.
    
    Args:
        input_pdf_path (str): Path to the original PDF.
        output_pdf_path (str): Where to save the extracted pages.
        page_numbers (list): List of page numbers (0-based or 1-based? See note below!).
    """
    # Initialize PDF reader and writer
    reader = PdfReader(input_pdf_path)
    writer = PdfWriter()

    # Loop through each requested page
    for page_num in page_numbers:
        # Check if the page exists
        if 0 <= page_num < len(reader.pages):
            writer.add_page(reader.pages[page_num])
        else:
            print(f"⚠️ Page {page_num + 1} does not exist (PDF has {len(reader.pages)} pages).")

    # Save the extracted pages to a new file
    with open(output_pdf_path, "wb") as output_file:
        writer.write(output_file)
    print(f"✅ Saved extracted pages to: {output_pdf_path}")

# Example: Extract pages 1, 3, and 5 (if 0-based, it's [0, 2, 4])
extract_pages(
    input_pdf_path="/Users/Learning/Desktop/PDF-slicer-python/grade 9-economics.pdf",
    output_pdf_path="/Users/Learning/Desktop/PDF-slicer-python/sliced_output.pdf",
    page_numbers=[0, 8, 9,10,11,12,13,14,15,16,17]  # Change this to your desired pages!
)