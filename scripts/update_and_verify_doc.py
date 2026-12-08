import sys
from pathlib import Path
import win32com.client

sys.stdout.reconfigure(encoding='utf-8')

docx_path = Path("d:/slider/real-estate-bigdata/deliverables/BAO_CAO_DO_AN_NHOM18.docx").resolve()

print(f"Opening {docx_path} in Word COM...")
word = win32com.client.Dispatch("Word.Application")
word.Visible = False

try:
    doc = word.Documents.Open(str(docx_path))
    
    # Update fields in the document
    try:
        doc.Fields.Update()
        print("Updated document fields.")
    except Exception as e:
        print(f"Fields update note: {e}")
        
    for toc in doc.TablesOfContents:
        try:
            toc.Update()
            print("Updated TableOfContents.")
        except Exception as e:
            print(f"TOC update note: {e}")
            
    # Compute total pages
    total_pages = doc.ComputeStatistics(2)
    print(f"Total physical pages in document: {total_pages}")
    
    # Save the updated document
    doc.Save()
    print("Saved document with updated Word fields.")

    # Check footer on last page
    # Go to end of document
    end_range = doc.Range(doc.Content.End - 1, doc.Content.End)
    last_page = end_range.Information(3) # wdActiveEndPageNumber
    print(f"Last page active page number: {last_page}")

    # Check first page (cover)
    start_range = doc.Range(0, 1)
    cover_page = start_range.Information(3)
    print(f"Cover page number: {cover_page}")

    # Check second page (Lời cảm ơn)
    p_thanks = doc.Paragraphs(10) # Around Lời cảm ơn
    for i in range(1, 20):
        p = doc.Paragraphs(i)
        if "LỜI CẢM ƠN" in p.Range.Text:
            print(f"Lời cảm ơn page: {p.Range.Information(3)}")
            break

finally:
    doc.Close(True)
    word.Quit()
    print("Word closed successfully.")
