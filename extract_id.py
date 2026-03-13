import pdfplumber
import re

def extract_id_from_pdf(pdf_path):
    # Regex pattern for the ID: Looks for a sequence of 
    # alphanumeric characters (usually long)
    # The example ID is: 22F52BB461384660E807D9B984D6A3D
    id_pattern = re.compile(r'[A-Z0-9]{30,}')
    
    ids = []

    with pdfplumber.open(pdf_path) as pdf:
        
        for page in pdf.pages:
            text = page.extract_text()
            
            # Search for the pattern
            match = id_pattern.search(text)
            
            if match:
                ids.append(match.group(0))
    
    print(f"{len(ids)} total; {len(set(ids))} unique")

# Usage
pdf_file = "Dynamik_24.06.2025.pdf"

extract_id_from_pdf(pdf_file)

# print(f"Detected ID: {extract_id_from_pdf(pdf_file)}")
