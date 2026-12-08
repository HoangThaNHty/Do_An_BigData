import sys
import win32com.client
from pathlib import Path

docx_path = Path("d:/slider/real-estate-bigdata/deliverables/BAO_CAO_DO_AN_NHOM18.docx").resolve()

try:
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    doc = word.Documents.Open(str(docx_path), ReadOnly=True)
    
    page_count = doc.ComputeStatistics(2) # 2 = wdStatisticPages
    print(f"Total pages: {page_count}")
    
    # Check paragraphs for headings
    headings = []
    for i in range(1, min(200, doc.Paragraphs.Count + 1)):
        p = doc.Paragraphs(i)
        st_name = str(p.Style.NameLocal)
        text = p.Range.Text.strip()
        if "Heading" in st_name or text.startswith("CHƯƠNG") or text.startswith("MỤC LỤC") or text.startswith("DANH MỤC") or text.startswith("LỜI"):
            pg = p.Range.Information(3) # 3 = wdActiveEndPageNumber
            headings.append((text[:50], st_name, pg))
    
    print("Found sample headings:")
    for h in headings[:15]:
        print(f"  Page {h[2]}: [{h[1]}] {h[0]}")
        
    doc.Close(False)
    word.Quit()
    print("Success!")
except Exception as e:
    print(f"Error: {e}")
