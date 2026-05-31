import fitz  # PyMuPDF

def redact_text_in_pdf(input_pdf: str, output_pdf: str, needle: str):
    """
    Redacts every occurrence of `needle` from the PDF by applying real PDF redactions.
    This removes the content (not just draws a black box).
    """
    doc = fitz.open(input_pdf)

    total_hits = 0
    for page in doc:
        # Find all instances of the exact string
        rects = page.search_for(needle)
        total_hits += len(rects)

        # Add a redaction annotation for each match
        for r in rects:
            page.add_redact_annot(r, fill=(0, 0, 0))  # black box

        # Apply redactions on this page (important!)
        if rects:
            page.apply_redactions(images=0)  # 0 = don't redact images

    doc.save(output_pdf, deflate=True, garbage=4)
    doc.close()
    print(f"Done. Redacted {total_hits} occurrence(s) of: {needle!r}")

if __name__ == "__main__":
    redact_text_in_pdf(
        input_pdf="input.pdf",
        output_pdf="redacted.pdf",
        needle="SECRET_TOKEN_123"
    )
