import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import win32com.client
from pathlib import Path

doc = docx.Document()
p0 = doc.add_paragraph("MỤC LỤC")

# Entry 1 with begin + instr + separate
p1 = doc.add_paragraph()
r_begin = parse_xml(f'<w:r {nsdecls("w")}><w:fldChar w:fldCharType="begin"/></w:r>')
r_instr = parse_xml(f'<w:r {nsdecls("w")}><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>')
r_sep = parse_xml(f'<w:r {nsdecls("w")}><w:fldChar w:fldCharType="separate"/></w:r>')
p1._p.append(r_begin)
p1._p.append(r_instr)
p1._p.append(r_sep)
p1.add_run("Chương 1 ..................... 2")

# Entry 2
p2 = doc.add_paragraph("Chương 2 ..................... 3")
r_end = parse_xml(f'<w:r {nsdecls("w")}><w:fldChar w:fldCharType="end"/></w:r>')
p2._p.append(r_end)

# Body
doc.add_page_break()
doc.add_paragraph("Chương 1", style='Heading 1')
doc.add_paragraph("Nội dung chương 1")
doc.add_page_break()
doc.add_paragraph("Chương 2", style='Heading 1')
doc.add_paragraph("Nội dung chương 2")

test_path = Path("d:/slider/real-estate-bigdata/deliverables/test_toc2.docx").resolve()
doc.save(str(test_path))

word = win32com.client.Dispatch("Word.Application")
word.Visible = False
try:
    wdoc = word.Documents.Open(str(test_path))
    print(f"Before update: {wdoc.Paragraphs.Count} paragraphs")
    for t in wdoc.TablesOfContents:
        t.Update()
    print(f"After update: {wdoc.Paragraphs.Count} paragraphs")
    wdoc.Save()
    print("Success updating embedded TOC!")
finally:
    wdoc.Close(False)
    word.Quit()
