import fitz
import pymupdf  # fitz
import hashlib


def redact_answers(input_pdf, output_pdf):
    print("Redacting answers of", input_pdf)
    doc = fitz.open(input_pdf)

    redactions = 0

    for page in doc:
        # Search for all occurrences of "FF"
        text_instances = page.search_for("FF ")

        for inst in text_instances:
            # 'inst' is a Rect object [x0, y0, x1, y1] where "FF" was found.
            # Based on your PDF code, the box is usually to the right
            # or slightly below the text.

            # Define a box that covers the area where your answer field lines are
            # You may need to tweak these offsets (+50, +25, etc)
            cover_rect = fitz.Rect(
                inst.x1 - 18, inst.y0 - 3, inst.x1 + 26, inst.y1 + 16
            )

            page.draw_rect(cover_rect, color=(0, 0, 0), fill=(0, 0, 0))
            redactions += 1

    print("Redacted", redactions, "fields, saving...")
    doc.save(output_pdf)


# unique id to make sure pdf's are comparable by name
def id_from_seed(seed: str):
    return hashlib.sha256(seed.encode()).hexdigest()[0:3]
