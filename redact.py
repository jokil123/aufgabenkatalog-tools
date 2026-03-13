import fitz
import pymupdf  # fitz

doc = fitz.open("Dynamik_24.06.2025.pdf")
# doc = fitz.open("page1.pdf")

for page in doc:
    # Search for all occurrences of "FF"
    text_instances = page.search_for("FF ")
    
    for inst in text_instances:
        # 'inst' is a Rect object [x0, y0, x1, y1] where "FF" was found.
        # Based on your PDF code, the box is usually to the right 
        # or slightly below the text.
        
        # Define a box that covers the area where your answer field lines are
        # You may need to tweak these offsets (+50, +25, etc)
        cover_rect = fitz.Rect(inst.x1 -18, inst.y0 - 3, inst.x1 + 26, inst.y1 + 16)
        
        page.draw_rect(cover_rect, color=(0, 0, 0), fill=(0, 0, 0))
        
# 2. Add page numbering
# We loop through again to add numbers to all pages
for i, page in enumerate(doc):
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
        color=(0, 0, 0)
    )
        
doc.save("Dynamik_24.06.2025_redacted.pdf")
