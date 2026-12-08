import sys
import docx
from pathlib import Path
import win32com.client

sys.stdout.reconfigure(encoding='utf-8')

docx_path = Path("d:/slider/real-estate-bigdata/deliverables/BAO_CAO_DO_AN_NHOM18_HOAN_CHINH_V2.docx").resolve()

print("="*60)
print(f"ANALYZING USER-EDITED FILE: {docx_path.name}")
print("="*60)

doc = docx.Document(str(docx_path))
print(f"Total paragraphs in docx: {len(doc.paragraphs)}")
print(f"Total tables in docx: {len(doc.tables)}")

# Check headings and font sizes
print("\n--- SAMPLE HEADINGS AND SIZES ---")
for i, p in enumerate(doc.paragraphs):
    st = p.style.name
    t = p.text.strip()
    if any(t.startswith(prefix) for prefix in ["CHƯƠNG", "1.", "2.", "3.", "4.", "PHỤ LỤC", "TÀI LIỆU", "LỜI"]):
        runs_info = []
        for r in p.runs[:3]:
            sz = r.font.size.pt if r.font.size else "inherit"
            b = r.font.bold
            runs_info.append(f"{r.text[:15]} (sz={sz}, b={b})")
        print(f"P{i:3d} [{st:12s}]: {t[:50]} | Runs: {'; '.join(runs_info)}")

# Check tables for '**' and background colors
print("\n--- CHECKING TABLES ---")
asterisk_cells = 0
for t_idx, table in enumerate(doc.tables):
    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            if "**" in cell.text or "*" in cell.text:
                asterisk_cells += 1
                if asterisk_cells <= 5:
                    print(f"Table {t_idx} Row {r_idx} Col {c_idx}: {cell.text.strip()[:60]}")

print(f"Total cells with asterisks: {asterisk_cells}")

# Now let's check with Word COM for page count
word = win32com.client.Dispatch("Word.Application")
word.Visible = False
try:
    wdoc = word.Documents.Open(str(docx_path), ReadOnly=True)
    total_pages = wdoc.ComputeStatistics(2)
    word_count = wdoc.ComputeStatistics(0)
    print(f"\nWord COM Statistics:")
    print(f"  Total physical pages: {total_pages}")
    print(f"  Total words: {word_count:,}")
finally:
    wdoc.Close(False)
    word.Quit()
