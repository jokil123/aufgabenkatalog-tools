import random
from pypdf import PdfWriter, PdfReader

def interleave_pdfs(pdf1_path, pdf2_path, output_path, page_count):
    # Read the two PDFs
    reader1 = PdfReader(pdf1_path)
    reader2 = PdfReader(pdf2_path)
    
    # Check if they have the same number of pages
    if len(reader1.pages) != len(reader2.pages):
        print(f"Warning: PDFs have different lengths ({len(reader1.pages)} vs {len(reader2.pages)}).")
        print("Interleaving up to the length of the shorter PDF.")

    writer = PdfWriter()

    # Loop through pages
    num_pages_total = min(len(reader1.pages), len(reader2.pages))
    
    selected_pages = random.sample(range(num_pages_total), page_count)
    
    for i in selected_pages:
        # Add page from first PDF
        writer.add_page(reader1.pages[i])
        # Add page from second PDF
        writer.add_page(reader2.pages[i])

    # Write the result to a file
    with open(output_path, "wb") as output_file:
        writer.write(output_file)
    
    print(f"Successfully created: {output_path}")

# --- Usage ---
pdf_a = "Dynamik_24.06.2025_redacted.pdf"
pdf_b = "Dynamik_24.06.2025.pdf"
output_file = "Dynamik_24.06.2025_redacted_answers.pdf"

interleave_pdfs(pdf_a, pdf_b, output_file, 297)