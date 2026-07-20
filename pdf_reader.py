from PyPDF2 import PdfReader


def read_pdf_tool(file_path: str) -> str:
    """Extracts text from a PDF, page by page. Returns an error string on failure
    instead of raising, so the calling agent can handle it gracefully."""
    try:
        text_chunks = []
        with open(file_path, "rb") as f:
            reader = PdfReader(f)
            for page_num, page in enumerate(reader.pages):
                content = page.extract_text()
                if content:
                    text_chunks.append(f"[Page {page_num + 1}]\n{content}")

        if not text_chunks:
            return "No extractable text found in this PDF (it may be a scanned image)."

        return "\n\n".join(text_chunks)

    except Exception as e:
        return f"Error reading PDF: {str(e)}"