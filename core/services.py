import mimetypes
from pdfminer.high_level import extract_text as pdf_extract_text
import docx2txt
def extract_text_from_file(path):
    if path.lower().endswith('.pdf'):
        try:
            return pdf_extract_text(path)
        except Exception:
            return ''
    elif path.lower().endswith(('.docx', '.doc')):
        try:
            return docx2txt.process(path)
        except Exception:
            return ''
    else:
        try:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception:
            return ''
def simple_retriever_answer(query, user, top_k=3):
    from .models import Document
    query_lower = query.lower()
    docs = Document.objects.filter(owner=user)
    results = []
    for d in docs:
        text = (d.text or '').lower()
        if not text:
            continue
        sentences = text.replace('\n', ' ').split('.')
        matches = [s.strip() for s in sentences if query_lower in s]
        if matches:
            snippet = '. '.join(matches[:top_k])
            results.append({'doc_id': str(d.id), 'filename': d.filename, 'snippet': snippet})
    if not results:
        return "I couldn't find content in your uploaded documents that matches the question. Try uploading documents or asking more general questions."
    answer_parts = [f"From {r['filename']}: {r['snippet']}" for r in results]
    return '\n\n'.join(answer_parts)
