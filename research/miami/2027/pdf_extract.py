#!/usr/bin/env python3
import sys
from pathlib import Path
try:
    from pypdf import PdfReader
except ImportError:
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        print("NO_PDF_LIB")
        sys.exit(2)
for arg in sys.argv[1:]:
    p = Path(arg)
    r = PdfReader(str(p))
    out = []
    for i, page in enumerate(r.pages):
        out.append(f"\n--- page {i+1} ---\n")
        out.append(page.extract_text() or "")
    txt = "".join(out)
    p.with_suffix(p.suffix + ".txt").write_text(txt)
    print(f"{p}: {len(txt)} chars, {len(r.pages)} pages")
