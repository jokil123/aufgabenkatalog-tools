import random
from pypdf import PdfWriter, PdfReader

from page_groups import extract_page_groups


def interleave_pdfs(pdf1_path, pdf2_path, output_path, randomize):
    print("interleaving ", pdf1_path, " and ", "pdf2_path")

    # Read the two PDFs
    reader1 = PdfReader(pdf1_path)
    reader2 = PdfReader(pdf2_path)

    # Check if they have the same number of pages
    if len(reader1.pages) != len(reader2.pages):
        print(
            f"Warning: PDFs have different lengths ({len(reader1.pages)} vs {len(reader2.pages)})."
        )
        print("Interleaving up to the length of the shorter PDF.")

    writer = PdfWriter()

    # find page groups
    print("Finding page groups")
    groups = list(extract_page_groups(pdf1_path).values())

    # Loop through pages
    # groups_total = len(groups)

    if randomize:
        print("shuffling pdf group order")
        group_order = random.sample(groups, len(groups))
    else:
        print("sorting pdf group order")
        group_order = groups
        group_order.sort(key=lambda x: x[0])

    for pages in group_order:
        for page in pages:
            # Add page from first PDF
            writer.add_page(reader1.pages[page])
        for page in pages:
            # Add page from second PDF
            writer.add_page(reader2.pages[page])

    # Write the result to a file
    with open(output_path, "wb") as output_file:
        writer.write(output_file)

    print(f"Successfully created: {output_path}")
