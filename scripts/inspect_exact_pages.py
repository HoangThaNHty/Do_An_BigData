import sys
import json
from pathlib import Path
import win32com.client

sys.stdout.reconfigure(encoding='utf-8')

docx_path = Path("d:/slider/real-estate-bigdata/deliverables/BAO_CAO_DO_AN_NHOM18.docx").resolve()

print(f"Opening {docx_path} in Word COM...")
word = win32com.client.Dispatch("Word.Application")
word.Visible = False

try:
    doc = word.Documents.Open(str(docx_path), ReadOnly=True)
    
    total_pages = doc.ComputeStatistics(2)
    print(f"Total physical pages in document: {total_pages}")
    
    headings_found = []
    figures_found = []
    tables_found = []
    
    para_count = doc.Paragraphs.Count
    print(f"Total paragraphs: {para_count}")
    
    past_toc = False
    
    for i in range(1, para_count + 1):
        p = doc.Paragraphs(i)
        st = str(p.Style.NameLocal)
        t = p.Range.Text.strip()
        if not t:
            continue
            
        pg = p.Range.Information(3) # wdActiveEndPageNumber
        
        # Detect when we are past TOC
        if "DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT" in t and ("Heading" in st or t.startswith("#") or pg >= 5):
            past_toc = True
            
        # Figures in body
        if t.startswith("Hình 3.") and pg > 10:
            figures_found.append((t, pg))
            
        # Tables in body
        if (t.startswith("Bảng 1.") or t.startswith("Bảng 3.")) and pg > 10:
            tables_found.append((t, pg))
            
        # Front matter headings before body
        if not past_toc:
            if any(t.startswith(fm) for fm in ["LỜI CẢM ƠN", "BẢNG PHÂN CÔNG", "LỊCH LÀM VIỆC", "MỤC LỤC", "DANH MỤC HÌNH", "DANH MỤC BẢNG", "DANH MỤC CÁC KÝ HIỆU"]):
                headings_found.append((t, st, pg))
        else:
            # Body headings: MUST have Heading style or be Chapter / Annex
            if "Heading" in st or t.startswith("CHƯƠNG") or t.startswith("PHỤ LỤC") or t.startswith("Phụ lục") or t.startswith("TÀI LIỆU"):
                headings_found.append((t, st, pg))

    print(f"\n--- BODY HEADINGS ({len(headings_found)}) ---")
    for h in headings_found:
        print(f"Page {h[2]}: [{h[1]}] {h[0][:75]}")

    print(f"\n--- FIGURES ({len(figures_found)}) ---")
    for f in figures_found:
        print(f"Page {f[1]}: {f[0][:75]}")

    print(f"\n--- TABLES ({len(tables_found)}) ---")
    for tb in tables_found:
        print(f"Page {tb[1]}: {tb[0][:75]}")

    # Output mapping structure
    with open("scripts/headings_and_pages.json", "w", encoding="utf-8") as f_out:
        json.dump({
            "total_pages": total_pages,
            "headings": [(h[0], h[2]) for h in headings_found],
            "figures": figures_found,
            "tables": tables_found
        }, f_out, ensure_ascii=False, indent=2)
    print("Saved scripts/headings_and_pages.json successfully.")

finally:
    doc.Close(False)
    word.Quit()
