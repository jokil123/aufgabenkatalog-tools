# number pages

import os
import pathlib
from enumerate import enumerate_pages
from interleave import interleave_pdfs
from redact import redact_answers
from watermark import watermark_pages

input_file = pathlib.Path("./Dynamik_24.06.2025.pdf")
output_path = pathlib.Path("./generated")
output_file_base = output_path.joinpath(input_file)

pathlib.Path(output_path).mkdir(exist_ok=True)

# watermark so ppl know where to find this tool
watermark_pages(
    f"{input_file}",
    f"{output_file_base.with_suffix('')}_w.pdf",
    "github.com/jokil123/aufgabenkatalog-tools",
)

# number pages
enumerate_pages(
    f"{output_file_base.with_suffix('')}_w.pdf",
    f"{output_file_base.with_suffix('')}_wn.pdf",
)

# redact answers
redact_answers(
    f"{output_file_base.with_suffix('')}_wn.pdf",
    f"{output_file_base.with_suffix('')}_wnr.pdf",
)

# interleave pages
interleave_pdfs(
    f"{output_file_base.with_suffix('')}_wnr.pdf",
    f"{output_file_base.with_suffix('')}_wn.pdf",
    f"{output_file_base.with_suffix('')}_wnri.pdf",
    False,
)

# randomize pages
interleave_pdfs(
    f"{output_file_base.with_suffix('')}_wnr.pdf",
    f"{output_file_base.with_suffix('')}_wn.pdf",
    f"{output_file_base.with_suffix('')}_wnrs.pdf",
    True,
)
