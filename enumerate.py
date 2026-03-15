import fitz


def enumerate_pages(input_pdf, output_pdf):
    print("Numbering Pages of ", input_pdf)
    doc = fitz.open(input_pdf)
    # 2. Add page numbering
    # We loop through again to add numbers to all pages
    for i in range(doc.page_count):
        page = doc.load_page(i)
        # Calculate page number (1-based index)
        page_num = i + 1

        # Define text and position
        text = f"- {page_num} -"

        # Get page dimensions to center the text
        page_rect = page.rect

        # Insert text at the bottom center
        # point(x, y): center x, near the bottom y
        page.insert_text(
            (page_rect.width / 2 - 20, page_rect.height - 20),
            text,
            fontsize=10,
            color=(0, 0, 0),
        )

    print("Saving as", output_pdf)
    doc.save(output_pdf)
