import sys, docx
from pathlib import Path
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding='utf-8')

sample_files = list(Path('deliverables').glob('*KhaiPhaDuLieu*.docx')) + list(Path('deliverables').glob('*14DHTH06*.docx'))
print(f"Found {len(sample_files)} sample files:")

for path in sample_files:
    print(f"\n==========================================")
    print(f"File: {path.name}")
    try:
        doc = docx.Document(str(path))
        print(f"Sections count: {len(doc.sections)}")
        for s_idx, s in enumerate(doc.sections):
            sectPr = s._sectPr
            pgNumType = sectPr.find(qn('w:pgNumType'))
            fmt = pgNumType.get(qn('w:fmt')) if pgNumType is not None else 'None'
            start = pgNumType.get(qn('w:start')) if pgNumType is not None else 'None'
            footer_text = ' '.join(p.text for p in s.footer.paragraphs).strip()
            header_text = ' '.join(p.text for p in s.header.paragraphs).strip()
            has_different_first = s.different_first_page_header_footer
            print(f"Section {s_idx}: fmt={fmt}, start={start}, diff_first={has_different_first}")
            print(f"  Footer text: '{footer_text}'")
            print(f"  Footer runs count: {sum(len(p.runs) for p in s.footer.paragraphs)}")
            
        # Also print TOC lines in sample doc if found
        print("\nChecking TOC in sample doc:")
        toc_lines = []
        for p in doc.paragraphs[:100]:
            if '\t' in p.text and any(c.isdigit() for c in p.text):
                toc_lines.append(p.text.strip())
        for tl in toc_lines[:15]:
            print(f"  {tl}")
    except Exception as e:
        print(f"Error reading {path}: {e}")
