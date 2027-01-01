import importlib
for m in ("pypdf", "PyPDF2", "pdfminer", "fitz"):
    try:
        importlib.import_module(m)
        print("OK", m)
    except Exception as e:
        print("NO", m, type(e).__name__)