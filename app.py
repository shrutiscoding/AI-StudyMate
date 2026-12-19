"""Day 1 Streamlit application for AI StudyMate.

Provides PDF upload and page-by-page text extraction using PyMuPDF.
Full RAG Q&A, embeddings, Supabase storage, quizzes, flashcards, and progress
tracking are intentionally not part of Day 1.
"""

import streamlit as st

from utils.pdf_processor import PDFProcessingError, extract_pdf_pages


def main() -> None:
    st.set_page_config(
        page_title="AI StudyMate",
        page_icon="🎓",
        layout="centered",
    )

    st.title("AI StudyMate – Document Q&A and Learning Companion")
    st.write(
        "Upload your PDF study materials to extract and review selectable text "
        "page by page. (Day 1 build: PDF upload and text extraction foundation.)"
    )

    st.divider()

    uploaded_file = st.file_uploader(
        "Upload a PDF study document",
        type=["pdf"],
        help="Only text-based PDF files are supported in this version.",
    )

    if uploaded_file is None:
        st.info("Select a PDF file above to get started.")
        return

    filename = uploaded_file.name
    if not filename.lower().endswith(".pdf"):
        st.error("Unsupported file type. Please upload a valid .pdf file.")
        return

    st.write(f"**Uploaded File:** `{filename}`")

    pdf_bytes = uploaded_file.read()
    try:
        result = extract_pdf_pages(pdf_bytes)
    except PDFProcessingError as exc:
        st.error(str(exc))
        return

    total_pages = result["total_pages"]
    pages = result["pages"]
    has_extractable_text = result["has_extractable_text"]

    st.success(f"PDF uploaded successfully! Detected {total_pages} page(s).")

    if not has_extractable_text:
        st.warning(
            "No extractable text was found in this PDF. It may be a scanned or "
            "image-only PDF, or contain blank pages. OCR is not implemented yet, "
            "so please upload a text-based PDF with selectable text."
        )
        return

    st.subheader("Extracted Text (Page by Page)")

    for page_item in pages:
        page_num = page_item["page_number"]
        page_text = page_item["text"]

        st.markdown(f"### Page {page_num}:")
        if page_text:
            st.text_area(
                label=f"Extracted text from Page {page_num}",
                value=page_text,
                height=180,
                disabled=True,
                label_visibility="collapsed",
                key=f"page_text_{page_num}",
            )
        else:
            st.caption(
                f"No selectable text found on Page {page_num} "
                "(page may be blank or image-only; OCR is not implemented yet)."
            )


if __name__ == "__main__":
    main()
