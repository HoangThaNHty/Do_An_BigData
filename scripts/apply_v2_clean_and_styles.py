import sys
import re
from pathlib import Path
import docx
from docx.shared import Pt, RGBColor
from lxml import etree

sys.stdout.reconfigure(encoding='utf-8')

target_path = Path("deliverables/BAO_CAO_DO_AN_NHOM18_HOAN_CHINH_V2.docx").resolve()
print(f"Loading {target_path}...")
doc = docx.Document(str(target_path))

# ---------------------------------------------------------------------------
# 1. FIX HEADING FONT SIZES & STYLES
# ---------------------------------------------------------------------------
print("\n[1] Applying Heading Font Sizes...")
h1_count = 0
h2_count = 0
h3_count = 0

for i, p in enumerate(doc.paragraphs):
    # Skip cover pages (P0 to P23)
    if i < 24:
        continue
        
    st = p.style.name
    
    if st == 'Heading 1':
        h1_count += 1
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(16.0)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0, 0, 0)
            
    elif st == 'Heading 2':
        h2_count += 1
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(13.0)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0, 0, 0)
            
    elif st == 'Heading 3':
        h3_count += 1
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(13.0)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0, 0, 0)

print(f"  Updated Headings: H1={h1_count} (16pt bold), H2={h2_count} (13pt bold), H3={h3_count} (13pt bold)")

# ---------------------------------------------------------------------------
# 2. CLEAN TABLES: REMOVE COLOR SHADING, FIX BORDERS, REMOVE ASTERISKS & BACKTICKS
# ---------------------------------------------------------------------------
print("\n[2] Cleaning Tables (Removing asterisks, backticks, color fills, fixing borders)...")

nsmap = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

def clean_cell_shading_and_borders(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    
    # 1. Clear shading
    for child in list(tcPr):
        if child.tag.endswith('shd'):
            tcPr.remove(child)
    shd = etree.Element('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}shd')
    shd.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val', 'clear')
    shd.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}color', 'auto')
    shd.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}fill', 'auto')
    tcPr.append(shd)
    
    # 2. Fix borders: change blue (93C5FD) or any color to clean gray/black (D1D5DB)
    for child in list(tcPr):
        if child.tag.endswith('tcBorders'):
            for b in list(child):
                color = b.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}color')
                if color and color.upper() in ['93C5FD', '3B82F6', '1E3A8A', '2563EB', '60A5FA']:
                    b.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}color', 'D1D5DB')

def clean_cell_text_and_format(cell, is_header=False):
    # Process each paragraph in cell
    for p in cell.paragraphs:
        full_text = p.text
        has_markdown_bold = '**' in full_text
        has_backticks = '`' in full_text
        
        if has_markdown_bold or has_backticks:
            # We need to rebuild runs
            # Parse segments
            # First clean backticks
            cleaned_text = full_text.replace('`', '')
            # Split by **bold**
            parts = re.split(r'(\*\*.*?\*\*)', cleaned_text)
            
            # Clear existing runs
            for r in p.runs:
                r.text = ""
                
            # Add runs
            for part in parts:
                if not part:
                    continue
                if part.startswith('**') and part.endswith('**'):
                    run_txt = part[2:-2]
                    r = p.add_run(run_txt)
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(12.0)
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(0, 0, 0)
                else:
                    r = p.add_run(part)
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(12.0)
                    r.font.bold = True if is_header else False
                    r.font.color.rgb = RGBColor(0, 0, 0)
        else:
            # No markdown asterisks, but ensure font, size, black color and header bold
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(12.0)
                if is_header:
                    r.font.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)

tables_cleaned = 0
for t_idx, table in enumerate(doc.tables):
    # Only clean tables 2 to 19 (data tables)
    if t_idx < 2:
        continue
        
    tables_cleaned += 1
    for r_idx, row in enumerate(table.rows):
        is_hdr = (r_idx == 0)
        for cell in row.cells:
            clean_cell_shading_and_borders(cell)
            clean_cell_text_and_format(cell, is_header=is_hdr)

print(f"  Cleaned {tables_cleaned} data tables successfully.")

# Save modified document
doc.save(str(target_path))
print(f"\nSaved updated document: {target_path.name}")
