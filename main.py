import pathlib
import random
from enumerate import enumerate_pages
from interleave import interleave_pdfs
from redact import id_from_seed, redact_answers
from watermark import watermark_pages
import argparse


def main():
    parser = argparse.ArgumentParser(
        prog="aufgabenkatalog-tools",
        description="helpful tools for the mechanik aufgabenkatalog",
        usage="python ./main.py <path-to-pdf>",
    )

    parser.add_argument("filename", help="path to the input pdf")
    parser.add_argument(
        "-o",
        "--output",
        default="./generated",
        help="the path where to place the generated files",
    )
    parser.add_argument(
        "-s", "--seed", default="respektive", help="seed for the random ordering"
    )

    args = parser.parse_args()

    input_file = pathlib.Path(args.filename)
    output_path = pathlib.Path(args.output)
    output_file_base = output_path.joinpath(input_file)

    print(
        f'Running tool for file "{input_file}" with seed "{args.seed}", saving results to "{output_path}"'
    )

    pathlib.Path(output_path).mkdir(exist_ok=True)

    # set see for random ordering
    random.seed(args.seed)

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
        f"{output_file_base.with_suffix('')}_wnrs_{id_from_seed(args.seed)}.pdf",
        True,
    )


if __name__ == "__main__":
    main()
