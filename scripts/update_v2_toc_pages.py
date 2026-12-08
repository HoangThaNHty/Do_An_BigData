import sys
import json
import docx

sys.stdout.reconfigure(encoding='utf-8')

data = json.load(open('scripts/resolved_v2_pages.json', encoding='utf-8'))
doc = docx.Document('deliverables/BAO_CAO_DO_AN_NHOM18_HOAN_CHINH_V2.docx')

print("Updating TOC, Figures, and Tables page numbers...")

# 1. Update TOC
for item in data['toc']:
    p_idx, title, old_pg, exact_pg = item
    p = doc.paragraphs[p_idx]
    # Update the last run that contains digits or text of old_pg
    found = False
    for r in reversed(p.runs):
        if r.text.strip() == str(old_pg):
            r.text = str(exact_pg)
            found = True
            break
    if not found:
        # Fallback: if not found in runs, check full text
        if '\t' in p.text:
            parts = p.text.split('\t')
            # Clear runs and recreate
            is_bold = any(r.font.bold for r in p.runs if r.text.strip())
            for r in p.runs:
                r.text = ""
            r1 = p.add_run(parts[0])
            r1.font.name = 'Times New Roman'
            r1.font.bold = is_bold
            r2 = p.add_run('\t')
            r3 = p.add_run(str(exact_pg))
            r3.font.name = 'Times New Roman'
            r3.font.bold = is_bold
    print(f"TOC P{p_idx:3d}: {title[:40]:40s} -> {exact_pg}")

# 2. Update Figures
for item in data['figures']:
    p_idx, title, old_pg, exact_pg = item
    p = doc.paragraphs[p_idx]
    found = False
    for r in reversed(p.runs):
        if r.text.strip() == str(old_pg):
            r.text = str(exact_pg)
            found = True
            break
    if not found:
        if '\t' in p.text:
            parts = p.text.split('\t')
            for r in p.runs:
                r.text = ""
            r1 = p.add_run(parts[0])
            r1.font.name = 'Times New Roman'
            r2 = p.add_run('\t')
            r3 = p.add_run(str(exact_pg))
            r3.font.name = 'Times New Roman'
    print(f"FIG P{p_idx:3d}: {title[:40]:40s} -> {exact_pg}")

# 3. Update Tables
for item in data['tables']:
    p_idx, title, old_pg, exact_pg = item
    p = doc.paragraphs[p_idx]
    found = False
    for r in reversed(p.runs):
        if r.text.strip() == str(old_pg):
            r.text = str(exact_pg)
            found = True
            break
    if not found:
        if '\t' in p.text:
            parts = p.text.split('\t')
            for r in p.runs:
                r.text = ""
            r1 = p.add_run(parts[0])
            r1.font.name = 'Times New Roman'
            r2 = p.add_run('\t')
            r3 = p.add_run(str(exact_pg))
            r3.font.name = 'Times New Roman'
    print(f"TBL P{p_idx:3d}: {title[:40]:40s} -> {exact_pg}")

doc.save('deliverables/BAO_CAO_DO_AN_NHOM18_HOAN_CHINH_V2.docx')
print("\nSuccessfully updated and saved BAO_CAO_DO_AN_NHOM18_HOAN_CHINH_V2.docx!")
