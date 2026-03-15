from typing import Dict, List
import pdfplumber
import re


def extract_page_groups(pdf_path) -> Dict[str, List[int]]:
    print("Extracting groups of ", pdf_path, ", this may take a while...")
    # Regex pattern for the ID: Looks for a sequence of
    # alphanumeric characters (usually long)
    # The example ID is: 22F52BB461384660E807D9B984D6A3D
    id_pattern = re.compile(r"[A-Z0-9]{30,}")

    page_groups = {}

    with pdfplumber.open(pdf_path) as pdf:
        for i in range(len(pdf.pages)):
            page = pdf.pages[i]
            text = page.extract_text()

            # Search for the pattern
            match = id_pattern.search(text)

            if not match:
                continue

            id = match.group(0)

            if not page_groups.get(id):
                page_groups[id] = []

            page_groups[id].append(i)

    print("Found ", len(page_groups), " page groups")
    return page_groups


def extract_id_from_pdf(pdf_path):
    # Regex pattern for the ID: Looks for a sequence of
    # alphanumeric characters (usually long)
    # The example ID is: 22F52BB461384660E807D9B984D6A3D
    id_pattern = re.compile(r"[A-Z0-9]{30,}")

    ids = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()

            # Search for the pattern
            match = id_pattern.search(text)

            if match:
                ids.append(match.group(0))

    print(f"{len(ids)} total; {len(set(ids))} unique")
