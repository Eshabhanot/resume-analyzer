from typing import Optional
import os


def extract_text_from_file(file_path: str) -> str:
    _, ext = os.path.splitext(file_path.lower())
    if ext == '.pdf':
        return _extract_from_pdf(file_path)
    if ext in {'.docx', '.doc'}:
        return _extract_from_docx(file_path)
    raise ValueError('Unsupported file format')


def _extract_from_pdf(file_path: str) -> str:
    try:
        import PyPDF2  # type: ignore
    except Exception as exc:
        raise RuntimeError('PyPDF2 is required to read PDF files') from exc

    text_parts = []
    with open(file_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            page_text: Optional[str] = page.extract_text()  # type: ignore
            if page_text:
                text_parts.append(page_text)
    return "\n".join(text_parts)


def _extract_from_docx(file_path: str) -> str:
    try:
        import docx  # python-docx
    except Exception as exc:
        raise RuntimeError('python-docx is required to read DOC/DOCX files') from exc

    doc = docx.Document(file_path)
    paragraphs = [p.text for p in doc.paragraphs if p.text]
    return "\n".join(paragraphs)

