"""PDF text extraction helper using PyMuPDF (fitz)."""

from typing import Dict, List

import fitz  # PyMuPDF


class PDFProcessingError(Exception):
    """Raised when an uploaded file cannot be read as a valid PDF."""


def extract_pdf_pages(pdf_bytes: bytes) -> Dict[str, object]:
    """Extract selectable text page by page from raw PDF bytes.

    Page numbers are 1-based (Page 1, Page 2, ...) for human-readable display.
    OCR is intentionally not performed in Day 1; pages without selectable text
    will have an empty ``text`` string and ``has_extractable_text`` will be
    False if no page contains extractable text.

    Args:
        pdf_bytes: Raw bytes read from the uploaded PDF file.

    Returns:
        A dictionary containing:
            - ``total_pages`` (int): Number of pages in the PDF.
            - ``pages`` (list[dict]): Items with ``page_number`` and ``text``.
            - ``has_extractable_text`` (bool): True if at least one page has text.

    Raises:
        PDFProcessingError: If the file is empty, corrupted, encrypted, or not
            a valid PDF document.
    """
    if not pdf_bytes:
        raise PDFProcessingError("The uploaded file is empty.")

    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    except Exception as exc:
        raise PDFProcessingError(
            "Invalid or corrupted PDF file. Please upload a valid PDF document."
        ) from exc

    try:
        if doc.is_encrypted:
            raise PDFProcessingError(
                "This PDF is password-protected. Please upload an unlocked PDF."
            )

        total_pages = len(doc)
        if total_pages == 0:
            raise PDFProcessingError("The uploaded PDF has no pages.")

        pages: List[Dict[str, object]] = []
        has_text = False

        # Start numbering at 1 for human-readable output (Page 1, Page 2, ...).
        for page_number, page in enumerate(doc, start=1):
            text = page.get_text("text").strip()
            if text:
                has_text = True
            pages.append(
                {
                    "page_number": page_number,
                    "text": text,
                }
            )

        return {
            "total_pages": total_pages,
            "pages": pages,
            "has_extractable_text": has_text,
        }
    except PDFProcessingError:
        raise
    except Exception as exc:
        raise PDFProcessingError(
            "An error occurred while reading text from the PDF."
        ) from exc
    finally:
        doc.close()
