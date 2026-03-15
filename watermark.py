import fitz


def watermark_pages(input_pdf, output_pdf, text):
    print("Adding watermark to", input_pdf)
    doc = fitz.open(input_pdf)
    # 2. Add page numbering
    # We loop through again to add numbers to all pages
    for i in range(doc.page_count):
        page = doc.load_page(i)

        # Get page dimensions to center the text
        page_rect = page.rect

        # Insert text at the bottom center
        # point(x, y): center x, near the bottom y
        page.insert_text(
            (15, page_rect.height - 10),
            text,
            fontsize=8,
            color=(0.2, 0.2, 0.2),
            rotate=90,
        )

    print("Saving as", output_pdf)
    doc.save(output_pdf)
