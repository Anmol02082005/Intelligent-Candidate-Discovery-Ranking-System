from docx import Document


def extract_jd_text(docx_path):
    doc = Document(docx_path)

    text = []

    for para in doc.paragraphs:
        if para.text.strip():
            text.append(para.text)

    return "\n".join(text)