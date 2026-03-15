# number pages

import os
import pathlib
from enumerate import enumerate_pages
from interleave import interleave_pdfs
from redact import redact_answers

input_file = pathlib.Path("./Dynamik_24.06.2025.pdf")
output_path = pathlib.Path("./generated")
output_file_base = output_path.joinpath(input_file)

pathlib.Path(output_path).mkdir(exist_ok=True)

enumerate_pages(f"{input_file}", f"{output_file_base.with_suffix('')}_n.pdf")

# redact answers

redact_answers(
    f"{output_file_base.with_suffix('')}_n.pdf",
    f"{output_file_base.with_suffix('')}_nr.pdf",
)

# interleave pages
interleave_pdfs(
    f"{output_file_base.with_suffix('')}_nr.pdf",
    f"{output_file_base.with_suffix('')}_n.pdf",
    f"{output_file_base.with_suffix('')}_nri.pdf",
    False,
)

# randomize pages
interleave_pdfs(
    f"{output_file_base.with_suffix('')}_nr.pdf",
    f"{output_file_base.with_suffix('')}_n.pdf",
    f"{output_file_base.with_suffix('')}_nrs.pdf",
    True,
)
