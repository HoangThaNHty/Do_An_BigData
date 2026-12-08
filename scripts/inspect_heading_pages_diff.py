import sys
from pathlib import Path
import win32com.client

sys.stdout.reconfigure(encoding='utf-8')
docx_path = Path("d:/slider/real-estate-bigdata/deliverables/BAO_CAO_DO_AN_NHOM18.docx").resolve()

word = win32com.client.Dispatch("Word.Application")
word.Visible = False

try:
    doc = word.Documents.Open(str(docx_path), ReadOnly=True)
    print("Page of key milestones:")
    for i in range(1, doc.Paragraphs.Count + 1):
        p = doc.Paragraphs(i)
        t = p.Range.Text.strip()
        st = str(p.Style.NameLocal)
        if any(t.startswith(prefix) for prefix in [
            "MỤC LỤC", "DANH MỤC HÌNH", "DANH MỤC BẢNG", "DANH MỤC CÁC KÝ",
            "CHƯƠNG 1.", "CHƯƠNG 2.", "CHƯƠNG 3.", "CHƯƠNG 4.", "TÀI LIỆU", "PHỤ LỤC", "Phụ lục D"
        ]) and ("Heading" in st or t.startswith("CHƯƠNG") or t.startswith("PHỤ") or t.startswith("TÀI") or t.startswith("Phụ")):
            pg = p.Range.Information(3)
            print(f"  Page {pg}: {t[:60]}")
finally:
    doc.Close(False)
    word.Quit()
