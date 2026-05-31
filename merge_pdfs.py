from pathlib import Path

try:
    import fitz  # PyMuPDF
except ModuleNotFoundError as exc:
    raise SystemExit(
        "PyMuPDF is required to merge PDFs. Install it with: python3 -m pip install PyMuPDF"
    ) from exc


# Update this path to the folder that contains the PDFs to merge.
PDF_FOLDER_PATH = r""
OUTPUT_FILE_NAME = "merged.pdf"


def merge_pdfs(folder_path: str, output_file_name: str = OUTPUT_FILE_NAME) -> Path:
    folder = Path(folder_path).expanduser()

    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")

    if not folder.is_dir():
        raise NotADirectoryError(f"Path is not a folder: {folder}")

    output_path = folder / output_file_name
    pdf_files = sorted(
        pdf
        for pdf in folder.iterdir()
        if pdf.is_file()
        and pdf.suffix.lower() == ".pdf"
        if pdf.resolve() != output_path.resolve()
    )

    if not pdf_files:
        raise FileNotFoundError(f"No PDF files found in folder: {folder}")

    merged_pdf = fitz.open()

    try:
        for pdf_file in pdf_files:
            print(f"Adding: {pdf_file.name}")
            with fitz.open(pdf_file) as source_pdf:
                merged_pdf.insert_pdf(source_pdf)

        merged_pdf.save(output_path, deflate=True, garbage=4)
    finally:
        merged_pdf.close()

    return output_path


if __name__ == "__main__":
    merged_file = merge_pdfs(PDF_FOLDER_PATH)
    print(f"Merged PDF created: {merged_file}")
