import sys
import json
import re
import docx
import pypdf

sys.stdout.reconfigure(encoding='utf-8')

# 1. Read all entries from DOCX
doc = docx.Document("deliverables/BAO_CAO_DO_AN_NHOM18_HOAN_CHINH_V2.docx")

toc_entries = []
for i in range(41, 134):
    p = doc.paragraphs[i]
    t = p.text.strip()
    if '\t' in t:
        title, old_page = t.split('\t')
        toc_entries.append((i, title.strip(), old_page.strip()))
    else:
        # Check if page is at the end (e.g. trailing numbers)
        m = re.search(r'^(.*?)\s*(\d+)$', t)
        if m:
            toc_entries.append((i, m.group(1).strip(), m.group(2).strip()))
        else:
            toc_entries.append((i, t, ""))

fig_entries = []
for i in range(135, 152):
    p = doc.paragraphs[i]
    t = p.text.strip()
    if '\t' in t:
        title, old_page = t.split('\t')
        fig_entries.append((i, title.strip(), old_page.strip()))
    else:
        m = re.search(r'^(.*?)\s*(\d+)$', t)
        if m:
            fig_entries.append((i, m.group(1).strip(), m.group(2).strip()))
        else:
            fig_entries.append((i, t, ""))

tbl_entries = []
for i in range(153, 169):
    p = doc.paragraphs[i]
    t = p.text.strip()
    if '\t' in t:
        title, old_page = t.split('\t')
        tbl_entries.append((i, title.strip(), old_page.strip()))
    else:
        m = re.search(r'^(.*?)\s*(\d+)$', t)
        if m:
            tbl_entries.append((i, m.group(1).strip(), m.group(2).strip()))
        else:
            tbl_entries.append((i, t, ""))

print(f"Loaded from DOCX: TOC={len(toc_entries)}, Figures={len(fig_entries)}, Tables={len(tbl_entries)}")

# 2. Read PDF text page by page
reader = pypdf.PdfReader("deliverables/temp_v2.pdf")
total_pdf_pages = len(reader.pages)
print(f"Total PDF pages: {total_pdf_pages}")

page_texts = {}
for pg_idx, page in enumerate(reader.pages):
    # 1-based page number
    page_num = pg_idx + 1
    # normalize text (remove multiple spaces, newlines)
    txt = page.extract_text() or ""
    clean_txt = " ".join(txt.split())
    page_texts[page_num] = (clean_txt, txt)

# 3. Search for headings in PDF (search from page 3 to total_pdf_pages)
# For TOC entries, we must match their appearance as real headings in the body, NOT inside TOC itself!
# TOC itself is on pages 8, 9, 10.
# Front matter headings:
# LỜI CẢM ƠN: page 3
# BẢNG PHÂN CÔNG: page 4
# LỊCH LÀM VIỆC: page 6
# MỤC LỤC: page 8
# DANH MỤC HÌNH ẢNH: page 11
# DANH MỤC BẢNG BIỂU: page 12
# DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT: page 13
# Body headings start at page 15 (CHƯƠNG 1)

def find_heading_page(title):
    # Special handling for front matter
    if title == "LỜI CẢM ƠN": return 3
    if "BẢNG PHÂN CÔNG" in title: return 4
    if "LỊCH LÀM VIỆC" in title: return 6
    if title == "MỤC LỤC": return 8
    if "DANH MỤC HÌNH ẢNH" in title: return 11
    if "DANH MỤC BẢNG BIỂU" in title: return 12
    if "DANH MỤC CÁC KÝ HIỆU" in title: return 13
    
    # Body headings: search from page 15 onwards
    # Extract search keyword
    # E.g. "CHƯƠNG 1. GIỚI THIỆU ĐỀ TÀI" -> search "CHƯƠNG 1"
    # "1.1 Bối cảnh và lý do chọn đề tài" -> search "1.1 Bối cảnh và lý do"
    clean_title = " ".join(title.split())
    # take first 40 chars or up to colon/dot
    prefix = clean_title[:40].strip()
    
    for pg in range(15, total_pdf_pages + 1):
        c_txt, raw_txt = page_texts[pg]
        if prefix in c_txt:
            return pg
            
    # Try shorter prefix
    prefix_short = clean_title[:25].strip()
    for pg in range(15, total_pdf_pages + 1):
        c_txt, raw_txt = page_texts[pg]
        if prefix_short in c_txt:
            return pg
            
    return None

def find_figure_page(title):
    # E.g. "Hình 3.1. Kiến trúc..."
    # search "Hình 3.1"
    m = re.match(r'(Hình\s+\d+\.\d+)', title)
    if m:
        num = m.group(1)
        for pg in range(15, total_pdf_pages + 1):
            c_txt, raw_txt = page_texts[pg]
            if num in c_txt:
                return pg
    return None

def find_table_page(title):
    # E.g. "Bảng 1.1. Bảng phân công..."
    # If Bảng 1.1: page 4
    # If Bảng 1.2: page 6
    if "Bảng 1.1" in title: return 4
    if "Bảng 1.2" in title: return 6
    if "Bảng 1.3" in title:
        for pg in range(15, total_pdf_pages + 1):
            if "Bảng 1.3" in page_texts[pg][0]:
                return pg
    m = re.match(r'(Bảng\s+\d+\.\d+)', title)
    if m:
        num = m.group(1)
        for pg in range(15, total_pdf_pages + 1):
            c_txt, raw_txt = page_texts[pg]
            if num in c_txt:
                return pg
    return None

print("\n--- RESOLVING TOC PAGES ---")
resolved_toc = []
for p_idx, title, old_pg in toc_entries:
    exact_pg = find_heading_page(title)
    resolved_toc.append((p_idx, title, old_pg, exact_pg))
    print(f"P{p_idx:3d}: {title[:50]:50s} | Old={old_pg:2s} -> Exact={exact_pg}")

print("\n--- RESOLVING FIGURE PAGES ---")
resolved_figs = []
for p_idx, title, old_pg in fig_entries:
    exact_pg = find_figure_page(title)
    resolved_figs.append((p_idx, title, old_pg, exact_pg))
    print(f"P{p_idx:3d}: {title[:50]:50s} | Old={old_pg:2s} -> Exact={exact_pg}")

print("\n--- RESOLVING TABLE PAGES ---")
resolved_tbls = []
for p_idx, title, old_pg in tbl_entries:
    exact_pg = find_table_page(title)
    resolved_tbls.append((p_idx, title, old_pg, exact_pg))
    print(f"P{p_idx:3d}: {title[:50]:50s} | Old={old_pg:2s} -> Exact={exact_pg}")

with open("scripts/resolved_v2_pages.json", "w", encoding="utf-8") as f:
    json.dump({
        "toc": resolved_toc,
        "figures": resolved_figs,
        "tables": resolved_tbls
    }, f, ensure_ascii=False, indent=2)
print("\nSaved scripts/resolved_v2_pages.json successfully.")
