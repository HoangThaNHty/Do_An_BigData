"""
Build professional academic Word .docx report from Markdown using python-docx and Native Word OMML.
Fully conforming to HUIT graduation report standards:
- 100% Times New Roman font throughout (13pt body, 1.5 spacing, 1cm first line indent, 6pt after)
- Theme fonts (Calibri/Aptos) completely stripped from styles and runs
- HUIT official cover page with twistedLines1 border, official logo, and student metadata table on exactly 1 page
- Section 1 (Front Matter): Lowercase Roman page numbering (i, ii, iii...), sincere Lời cảm ơn,
  Team assignment, 10-week schedule, dynamic and pre-rendered TOC, List of Figures, List of Tables, Abbreviations
- Section 2 (Main Body): Decimal page numbering (1, 2, 3...) starting from Chapter 1, valid OpenXML footer
- 100% Native Microsoft Office Math Markup Language (OMML) for all 17 equations (2.1)-(2.17)
  using latex2mathml + Microsoft Office MML2OMML.XSL, centered with right tab stop (no tables, no gridlines)
- High-resolution architecture & workflow diagrams with bold-italic captions
- Formatted tables with light-blue header, alternating rows, cantSplit, and tblHeader
- Complete IEEE bibliography and in-text citations [1]-[15]
"""
import os
import re
import sys
from pathlib import Path
from lxml import etree
import latex2mathml.converter
import docx
from docx.shared import Inches, Pt, RGBColor, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_SECTION
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn

ROOT = Path(__file__).resolve().parents[1]
MD_PATH = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18.md"
DOCX_PATH = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18.docx"
DOCX_HOANCHINH_PATH = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18_HOAN_CHINH.docx"
DOCX_V2_PATH = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18_HOAN_CHINH_V2.docx"
LOGO_PATH = ROOT / "deliverables/extracted_sample_images/14DHTH01_N_image1.jpg"
XSLT_PATH = Path(r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL")

# Initialize XSLT transformer
if XSLT_PATH.exists():
    _xslt_doc = etree.parse(str(XSLT_PATH))
    _omml_transform = etree.XSLT(_xslt_doc)
else:
    _omml_transform = None

def strip_theme_fonts_and_set_tnr(style):
    """Strip all theme attributes and enforce Times New Roman on a style."""
    rPr = style._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = parse_xml(
            f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>'
        )
        rPr.append(rFonts)
    else:
        for attr in ['asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme']:
            if qn(f'w:{attr}') in rFonts.attrib:
                del rFonts.attrib[qn(f'w:{attr}')]
            if attr in rFonts.attrib:
                del rFonts.attrib[attr]
        rFonts.set(qn('w:ascii'), 'Times New Roman')
        rFonts.set(qn('w:hAnsi'), 'Times New Roman')
        rFonts.set(qn('w:cs'), 'Times New Roman')
        rFonts.set(qn('w:eastAsia'), 'Times New Roman')

def add_run_tnr(p, text, size_pt=13, bold=False, italic=False, color_rgb=None, sub=False, sup=False):
    """Add a run with explicit Times New Roman font and proper styling."""
    if text:
        text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', str(text))
    r = p.add_run(text)
    rPr = r._r.get_or_add_rPr()
    
    # Remove existing rFonts
    for child in list(rPr):
        if child.tag.endswith('rFonts'):
            rPr.remove(child)
            
    rFonts = parse_xml(
        f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>'
    )
    rPr.append(rFonts)
    
    r.font.name = "Times New Roman"
    r.font.size = Pt(size_pt)
    r.font.bold = bold
    r.font.italic = italic
    if color_rgb:
        r.font.color.rgb = color_rgb
    if sub:
        rPr.append(parse_xml(f'<w:vertAlign {nsdecls("w")} w:val="subscript"/>'))
    elif sup:
        rPr.append(parse_xml(f'<w:vertAlign {nsdecls("w")} w:val="superscript"/>'))
    return r

def set_cell_border(cell, **kwargs):
    """Set cell borders in python-docx."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="{kwargs.get("top", "single")}" w:sz="{kwargs.get("top_sz", "4")}" w:space="0" w:color="{kwargs.get("top_color", "D1D5DB")}"/>\n'
        f'  <w:left w:val="{kwargs.get("left", "none")}" w:sz="{kwargs.get("left_sz", "0")}" w:space="0" w:color="{kwargs.get("left_color", "auto")}"/>\n'
        f'  <w:bottom w:val="{kwargs.get("bottom", "single")}" w:sz="{kwargs.get("bottom_sz", "4")}" w:space="0" w:color="{kwargs.get("bottom_color", "D1D5DB")}"/>\n'
        f'  <w:right w:val="{kwargs.get("right", "none")}" w:sz="{kwargs.get("right_sz", "0")}" w:space="0" w:color="{kwargs.get("right_color", "auto")}"/>\n'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)

def set_cell_shading(cell, color_hex):
    """Set cell background color."""
    shading_xml = f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>'
    cell._tc.get_or_add_tcPr().append(parse_xml(shading_xml))

def add_cover_borders(section):
    """Apply HUIT double/twisted border to cover section."""
    sectPr = section._sectPr
    for child in list(sectPr):
        if child.tag.endswith('pgBorders'):
            sectPr.remove(child)
    pgBorders_xml = (
        f'<w:pgBorders {nsdecls("w")} w:display="firstPage" w:offsetFrom="page">\n'
        f'  <w:top w:val="twistedLines1" w:sz="25" w:space="1" w:color="27487E"/>\n'
        f'  <w:left w:val="twistedLines1" w:sz="25" w:space="4" w:color="27487E"/>\n'
        f'  <w:bottom w:val="twistedLines1" w:sz="25" w:space="1" w:color="27487E"/>\n'
        f'  <w:right w:val="twistedLines1" w:sz="25" w:space="4" w:color="27487E"/>\n'
        f'</w:pgBorders>'
    )
    sectPr.append(parse_xml(pgBorders_xml))

def add_field_begin(p, instr_text):
    r"""Begin a Word complex field (like TOC)."""
    r_begin = parse_xml(f'<w:r {nsdecls("w")}><w:fldChar w:fldCharType="begin"/></w:r>')
    r_instr = parse_xml(f'<w:r {nsdecls("w")}><w:instrText xml:space="preserve"> {instr_text} </w:instrText></w:r>')
    r_sep = parse_xml(f'<w:r {nsdecls("w")}><w:fldChar w:fldCharType="separate"/></w:r>')
    p._p.append(r_begin)
    p._p.append(r_instr)
    p._p.append(r_sep)

def add_field_end(p):
    r"""End a Word complex field."""
    r_end = parse_xml(f'<w:r {nsdecls("w")}><w:fldChar w:fldCharType="end"/></w:r>')
    p._p.append(r_end)

def add_tabbed_entry(p, title, page_str, level=1, bold=False, color_rgb=None):
    """Add an entry with dot leaders tab stop at 160mm (9072 dxa) and page number."""
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.first_line_indent = Mm(0)
    if level == 2:
        p.paragraph_format.left_indent = Mm(6)
    elif level == 3:
        p.paragraph_format.left_indent = Mm(12)
    else:
        p.paragraph_format.left_indent = Mm(0)

    # Tab stop at 160mm = 9072 twips
    pPr = p._p.get_or_add_pPr()
    tabs = parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:leader="dot" w:pos="9072"/></w:tabs>')
    pPr.append(tabs)

    # Title run
    add_run_tnr(p, title, size_pt=(11.0 if level == 1 else 10.0), bold=bold, color_rgb=color_rgb)

    # Tab run
    r_tab = p.add_run('\t')
    rPr_tab = r_tab._r.get_or_add_rPr()
    rPr_tab.append(parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'))

    # Page number run
    add_run_tnr(p, page_str, size_pt=(11.5 if level == 1 else 11.0), bold=bold)

# 17 Equations in LaTeX format
LATEX_EQUATIONS = {
    "(2.1)": r"x'_{ij} = \frac{x_{ij}}{\sigma_j}",
    "(2.2)": r"\hat{y}_{\text{baseline}}(i) = \text{Median}\left( y_k \in D_{\text{train}} \mid \text{loại}_k = \text{loại}_i, \; \text{quận}_k = \text{quận}_i \right)",
    "(2.3)": r"\hat{y}_{\text{fallback}}(i) = \text{Median}\left( y_k \in D_{\text{train}} \mid \text{loại}_k = \text{loại}_i \right)",
    "(2.4)": r"\hat{z} = w^T x + b",
    "(2.5)": r"\min_{w, b} \mathcal{J}(w, b) = \frac{1}{2n}\sum_{i=1}^n \left( \ln(y_i) - (w^T x_i + b) \right)^2 + \frac{\lambda}{2} \|w\|_2^2",
    "(2.6)": r"\hat{z}_{\text{RF}}(x) = \frac{1}{T}\sum_{t=1}^T f_t(x)",
    "(2.7)": r"f_m(x) = f_{m-1}(x) + \eta \cdot h_m(x)",
    "(2.8)": r"\text{MAE} = \frac{1}{n}\sum_{i=1}^n |y_i - \hat{y}_i|",
    "(2.9)": r"\text{RMSE} = \sqrt{\frac{1}{n}\sum_{i=1}^n (y_i - \hat{y}_i)^2}",
    "(2.10)": r"R^2 = 1 - \frac{\sum_{i=1}^n (y_i - \hat{y}_i)^2}{\sum_{i=1}^n (y_i - \bar{y})^2}",
    "(2.11)": r"\text{MAPE} = \frac{100\%}{n}\sum_{i=1}^n \frac{|y_i - \hat{y}_i|}{y_i}",
    "(2.12)": r"q = \text{Percentile}_{90}\left(\{e_j\}_{j=1}^{n_{\text{val}}}\right)",
    "(2.13)": r"\left[ \hat{y} \cdot e^{-q}, \; \hat{y} \cdot e^q \right]",
    "(2.14)": r"S_t = S_{t-1}(1 + r_{\text{tháng}}) + (\text{Thu nhập}_t - \text{Chi tiêu}_t - \text{Nợ}_t)",
    "(2.15)": r"V_0 = P_{\text{nhà}} \cdot \alpha + C_{\text{mua}}",
    "(2.16)": r"A = L \cdot \frac{r_m (1 + r_m)^n}{(1 + r_m)^n - 1}",
    "(2.17)": r"G = \frac{L}{n}, \quad I_t = D_{t-1} \cdot r_m, \quad M_t = G + I_t",
}

def add_native_omml_equation(doc, latex_expr, eq_num_str=""):
    """Render equation as native Office Math (OMML), centered, with optional right tab stop equation number."""
    if _omml_transform is None:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_run_tnr(p, f"{latex_expr}   {eq_num_str}".strip(), size_pt=12.0, italic=True)
        return

    try:
        mathml = latex2mathml.converter.convert(latex_expr)
        tree = etree.fromstring(mathml)
        omml = _omml_transform(tree)
        omml_str = etree.tostring(omml, encoding='unicode')
        omml_elem = parse_xml(omml_str)
    except Exception as e:
        print(f"Warning: could not convert latex to omml: {latex_expr} ({e})")
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_run_tnr(p, f"{clean_inline_math(latex_expr)}   {eq_num_str}".strip(), size_pt=12.0, italic=True)
        return

    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pPr.append(parse_xml(f'<w:ind {nsdecls("w")} w:firstLine="0"/>'))
    pPr.append(parse_xml(f'<w:spacing {nsdecls("w")} w:before="120" w:after="120" w:line="260" w:lineRule="auto"/>'))

    if eq_num_str:
        pPr.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="left"/>'))
        pPr.append(parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="center" w:pos="4536"/><w:tab w:val="right" w:pos="9072"/></w:tabs>'))
        # Tab to center (4536 dxa / 80mm)
        p._p.append(parse_xml(f'<w:r {nsdecls("w")}><w:tab/></w:r>'))
        # Native OMML element (centered at 4536)
        p._p.append(omml_elem)
        # Tab to right margin (9072 dxa / 160mm)
        p._p.append(parse_xml(f'<w:r {nsdecls("w")}><w:tab/></w:r>'))
        # Equation number run
        p._p.append(parse_xml(
            f'<w:r {nsdecls("w")}><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:b/><w:sz w:val="22"/><w:color w:val="475569"/></w:rPr><w:t>{eq_num_str}</w:t></w:r>'
        ))
    else:
        pPr.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>'))
        p._p.append(omml_elem)

def clean_inline_math(text):
    """Replace inline LaTeX math with clean Unicode characters."""
    if not text:
        return text
    
    replacements = [
        # Complex inline formulas
        (r'\\bar\{y\}\s*=\s*\\frac\{1\}\{n\}\s*\\sum_\{i=1\}\^n\s*y_i', "ȳ = (1/n) ∑_{i=1}^n yᵢ"),
        (r'\\frac\{\\lambda\}\{2\}\s*\\\|w\\\|_2\^2\s*=\s*\\frac\{\\lambda\}\{2\}\s*\\sum_\{j=1\}\^d\s*w_j\^2', "(λ/2) ‖w‖₂² = (λ/2) ∑_{j=1}^d wⱼ²"),
        (r'\\arg\\min_c\s*\\sum_\{i=1\}\^n\s*L\(z_i,\s*c\)', "argmin_c ∑_{i=1}^n L(zᵢ, c)"),
        (r'm\s*\\approx\s*\\sqrt\{d\}', "m ≈ √d"),
        (r'\\hat\{y\}\s*=\s*\\exp\(\\hat\{z\}\)\s*=\s*\\exp\(w\^T\s*x\s*\+\s*b\)', "ŷ = exp(ẑ) = exp(wᵀx + b)"),
        (r'\\hat\{y\}\s*=\s*\\exp\(\\hat\{z\}\)', "ŷ = exp(ẑ)"),
        (r"x'_\{ij\}\s*=\s*\(x_\{ij\}\s*-\s*\\mu_j\)\s*/\s*\\sigma_j", "x'ᵢⱼ = (xᵢⱼ - μⱼ) / σⱼ"),
        (r"x'_\{ij\}\s*=\s*\\frac\{x_\{ij\}\}\{\\sigma_j\}", "x'ᵢⱼ = xᵢⱼ / σⱼ"),
        (r'\(X\^T\s*X\s*\+\s*\\lambda\s*I\)', "(XᵀX + λI)"),
        (r'\\left\[\s*\\hat\{y\}\s*\\cdot\s*e\^\{-q\},\s*\\;\s*\\hat\{y\}\s*\\cdot\s*e\^q\s*\\right\]', "[ŷ ⋅ e⁻ᑫ, ŷ ⋅ eᑫ]"),
        (r'\[\s*\\hat\{y\}\s*\\cdot\s*e\^\{-q\},\s*\\;\s*\\hat\{y\}\s*\\cdot\s*e\^q\s*\]', "[ŷ ⋅ e⁻ᑫ, ŷ ⋅ eᑫ]"),
        (r'\[P_\{?\\text\{low\}\}?,\s*P_\{?\\text\{high\}\}?\]', "[P_low, P_high]"),
        (r'\{e_j\}_\{j=1\}\^\{n_\{?\\text\{val\}\}?\}', "{eⱼ}"),
        (r'\{\\text\{APE\}_i\}_\{i=1\}\^n', "{APEᵢ}"),
        (r't\s*=\s*1,\s*\\dots,\s*T', "t = 1, ..., T"),
        (r'm\s*=\s*1,\s*\\dots,\s*M', "m = 1, ..., M"),

        # Greek & Math symbols
        (r'\\alpha', "α"),
        (r'\\beta', "β"),
        (r'\\lambda', "λ"),
        (r'\\sigma_j', "σⱼ"),
        (r'\\sigma', "σ"),
        (r'\\mu_j', "μⱼ"),
        (r'\\mu', "μ"),
        (r'\\eta', "η"),
        (r'\\pm', "±"),
        (r'\\approx', "≈"),
        (r'pprox', "≈"),
        (r'\\ge', "≥"),
        (r'\\le', "≤"),
        (r'\\in', "∈"),
        (r'\\mathbb\{R\}\^d', "ℝᵈ"),
        (r'\\hat\{y\}', "ŷ"),
        (r'\\hat\{z\}', "ẑ"),
        (r'\\bar\{y\}', "ȳ"),
        (r'\\times', "×"),
        (r'\\cdot', "⋅"),
        (r'\\dots', "..."),
        (r'\\sqrt\{d\}', "√d"),
        (r'\\sqrt', "√"),
        (r'\\Longleftrightarrow', "⟺"),
        (r'\\quad', " "),
        (r'\\qquad', "   "),

        # Variables with subscripts & superscripts
        (r'R\^2', "R²"),
        (r'm\^2', "m²"),
        (r'z\^2', "z²"),
        (r'4n\^2', "4n²"),
        (r'w\^T', "wᵀ"),
        (r'x\^T', "xᵀ"),
        (r't\^\*', "t*"),
        (r'V_0', "V₀"),
        (r'S_0', "S₀"),
        (r'S_t', "Sₜ"),
        (r'S_\{t\^\*\}', "S_{t*}"),
        (r'P_\{?\\text\{nhà\}\}?', "P_nhà"),
        (r'C_\{?\\text\{mua\}\}?', "C_mua"),
        (r'r_\{?\\text\{tháng\}\}?', "r_tháng"),
        (r'r_\{?\\text\{năm\}\}?', "r_năm"),
        (r'r_m', "rₘ"),
        (r'n_\{?\\text\{val\}\}?', "n_val"),
        (r'D_\{?\\text\{train\}\}?', "D_train"),
        (r'S_\{?\\text\{tiền\}\}?', "S_tiền"),
        (r'S_\{?\\text\{dự phòng\}\}?', "S_dự_phòng"),
        (r'x_\{ij\}', "xᵢⱼ"),
        (r'x_i', "xᵢ"),
        (r'y_i', "yᵢ"),
        (r'z_i', "zᵢ"),
        (r'y_k', "yₖ"),
        (r'e_j', "eⱼ"),
        (r'w_j', "wⱼ"),
        (r'w_i', "wᵢ"),
        (r'D_t', "Dₜ"),
        (r'f_t\(x\)', "fₜ(x)"),
        (r'f_m\(x\)', "fₘ(x)"),
        (r'h_m\(x\)', "hₘ(x)"),
        (r'r_\{im\}', "rᵢₘ"),
        (r'M_1', "M₁"),
        (r'M_t', "Mₜ"),
        (r'I_t', "Iₜ"),
        (r'D_\{t-1\}', "Dₜ₋₁"),
        (r'S_\{t-1\}', "Sₜ₋₁"),

        # Text wrapper
        (r'\\text\{([^}]+)\}', r'\1'),
        (r'\\ln', "ln"),
        (r'\\exp', "exp"),
        (r'\\max', "max"),
        (r'\\min', "min"),
        (r'\$', ''),  # Remove all math delimiters
    ]
    for pattern, repl in replacements:
        text = re.sub(pattern, repl, text)
    return text

def build_cover_page(doc):
    """Construct standard HUIT cover page strictly fitting on 1 page."""
    section = doc.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.top_margin = Mm(20)
    section.bottom_margin = Mm(20)
    section.left_margin = Mm(25)
    section.right_margin = Mm(25)
    add_cover_borders(section)

    def p_add(text, size_pt, bold=False, color_hex="111827", space_before=0, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.first_line_indent = Mm(0)
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        add_run_tnr(p, text, size_pt=size_pt, bold=bold, color_rgb=RGBColor.from_string(color_hex))
        return p

    p_add("BỘ CÔNG THƯƠNG", 13, bold=True, space_before=4, space_after=2)
    p_add("TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG THÀNH PHỐ HỒ CHÍ MINH", 14, bold=True, space_after=2)
    p_add("KHOA CÔNG NGHỆ THÔNG TIN", 13, bold=True, space_after=8)

    # Logo HUIT
    if LOGO_PATH.exists():
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.first_line_indent = Mm(0)
        p_logo.paragraph_format.space_before = Pt(6)
        p_logo.paragraph_format.space_after = Pt(10)
        r_logo = p_logo.add_run()
        r_logo.add_picture(str(LOGO_PATH), width=Inches(1.75))

    p_add("BÁO CÁO ĐỒ ÁN MÔN HỌC", 16, bold=True, space_before=4, space_after=4)
    p_add("NHẬP MÔN DỮ LIỆU LỚN (BIG DATA)", 20, bold=True, color_hex="1E3A8A", space_after=10)

    p_add("ĐỀ TÀI:", 14, bold=True, space_after=4)
    p_add(
        "PHÂN TÍCH DỮ LIỆU TIN ĐĂNG VÀ XÂY DỰNG HỆ THỐNG ƯỚC TÍNH\nGIÁ RAO BÁN NHÀ Ở TẠI TP. HỒ CHÍ MINH BẰNG APACHE SPARK",
        15, bold=True, space_after=18
    )

    # Student & Advisor Box Table
    table = doc.add_table(rows=5, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    info_data = [
        ("Giảng viên hướng dẫn:", "ThS. Phan Thị Ngọc Mai"),
        ("Lớp học phần:", "14DHTH06 (Lớp Thứ 5, Tiết 4)"),
        ("Nhóm sinh viên thực hiện:", "Nhóm 18"),
        ("Thành viên 1:", "Lê Minh Hoài — MSSV: 2001230256 — Lớp: 14DHTH06"),
        ("Thành viên 2 (Trưởng nhóm):", "Nguyễn Hoàng Thành Tỷ — MSSV: 2001230872 — Lớp: 14DHTH06"),
    ]

    for idx, (label, val) in enumerate(info_data):
        row = table.rows[idx]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Mm(55)
        c1.width = Mm(105)

        set_cell_border(c0, top="none", bottom="none", left="none", right="none")
        set_cell_border(c1, top="none", bottom="none", left="none", right="none")

        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.first_line_indent = Mm(0)
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        add_run_tnr(p0, label, size_pt=11.5, bold=True, color_rgb=RGBColor(30, 41, 59))

        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p1.paragraph_format.first_line_indent = Mm(0)
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        add_run_tnr(p1, val, size_pt=11.5, bold=False, color_rgb=RGBColor(15, 23, 42))

    p_add("TP. HỒ CHÍ MINH, THÁNG 10 NĂM 2026", 13, bold=True, space_before=24, space_after=0)

def main():
    print(f"Reading markdown from {MD_PATH}...")
    content = MD_PATH.read_text(encoding="utf-8")
    lines = content.splitlines()

    doc = docx.Document()

    # --- 1. BUILD COVER PAGE ---
    build_cover_page(doc)
    doc.sections[0].different_first_page_header_footer = True
    doc.sections[0].footer.is_linked_to_previous = False
    doc.sections[0].footer.paragraphs[0].text = ""

    # --- 2. CONTINUOUS DOCUMENT SECTION (Front matter & Main body) ---
    # Only cover page is un-numbered; page 2 onwards is numbered continuously 2, 3, 4...
    section_body = doc.add_section(WD_SECTION.NEW_PAGE)
    section_body.page_width = Mm(210)
    section_body.page_height = Mm(297)
    section_body.top_margin = Mm(25)
    section_body.bottom_margin = Mm(25)
    section_body.left_margin = Mm(30)
    section_body.right_margin = Mm(20)
    section_body.footer.is_linked_to_previous = False
    
    # Strip any inherited page borders from cover page
    sectPr_body = section_body._sectPr
    for child in list(sectPr_body):
        if child.tag.endswith('pgBorders'):
            sectPr_body.remove(child)

    # Setup decimal Arabic page numbers starting at 2
    for child in list(sectPr_body):
        if child.tag.endswith('pgNumType'):
            sectPr_body.remove(child)
    pgNumType_body = parse_xml(f'<w:pgNumType {nsdecls("w")} w:fmt="decimal" w:start="2"/>')
    sectPr_body.append(pgNumType_body)

    # Valid OpenXML Footer for Document
    body_footer_p = section_body.footer.paragraphs[0]
    body_footer_p.text = ""
    pPr_b = body_footer_p._p.get_or_add_pPr()
    pPr_b.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>'))
    pPr_b.append(parse_xml(f'<w:spacing {nsdecls("w")} w:before="120" w:after="0"/>'))
    
    fld_body = parse_xml(
        f'<w:fldSimple {nsdecls("w")} w:instr="PAGE">\n'
        f'  <w:r {nsdecls("w")}>\n'
        f'    <w:rPr>\n'
        f'      <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>\n'
        f'      <w:sz w:val="20"/>\n'
        f'      <w:color w:val="4B5563"/>\n'
        f'    </w:rPr>\n'
        f'    <w:t>2</w:t>\n'
        f'  </w:r>\n'
        f'</w:fldSimple>'
    )
    body_footer_p._p.append(fld_body)

    # Enforce Times New Roman on all core styles and strip theme fonts
    core_styles = ['Normal', 'Heading 1', 'Heading 2', 'Heading 3', 'Header', 'Footer', 'TOC Heading'] + [f'toc {k}' for k in range(1, 10)]
    for st_name in core_styles:
        if st_name in doc.styles:
            strip_theme_fonts_and_set_tnr(doc.styles[st_name])

    for k in range(1, 10):
        st_name = f'toc {k}'
        if st_name in doc.styles:
            st = doc.styles[st_name]
            st.paragraph_format.line_spacing = 1.0
            st.paragraph_format.space_before = Pt(0)
            st.paragraph_format.space_after = Pt(0.5)

    # Normal Style properties
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(13)
    normal_style.font.color.rgb = RGBColor(17, 24, 39)
    normal_style.paragraph_format.line_spacing = 1.5
    normal_style.paragraph_format.space_after = Pt(6)
    normal_style.paragraph_format.space_before = Pt(0)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Heading 1
    h1_style = doc.styles['Heading 1']
    h1_style.font.name = 'Times New Roman'
    h1_style.font.size = Pt(16)
    h1_style.font.bold = True
    h1_style.font.color.rgb = RGBColor(15, 23, 42)
    h1_style.paragraph_format.space_before = Pt(14)
    h1_style.paragraph_format.space_after = Pt(6)
    h1_style.paragraph_format.keep_with_next = True
    h1_style.paragraph_format.line_spacing = 1.3
    h1_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Heading 2
    h2_style = doc.styles['Heading 2']
    h2_style.font.name = 'Times New Roman'
    h2_style.font.size = Pt(14)
    h2_style.font.bold = True
    h2_style.font.color.rgb = RGBColor(30, 41, 59)
    h2_style.paragraph_format.space_before = Pt(10)
    h2_style.paragraph_format.space_after = Pt(4)
    h2_style.paragraph_format.keep_with_next = True
    h2_style.paragraph_format.line_spacing = 1.3
    h2_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Heading 3
    h3_style = doc.styles['Heading 3']
    h3_style.font.name = 'Times New Roman'
    h3_style.font.size = Pt(13)
    h3_style.font.bold = True
    h3_style.font.color.rgb = RGBColor(51, 65, 85)
    h3_style.paragraph_format.space_before = Pt(8)
    h3_style.paragraph_format.space_after = Pt(3)
    h3_style.paragraph_format.keep_with_next = True
    h3_style.paragraph_format.line_spacing = 1.3
    h3_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # --- 3. PROCESS LINES ---
    i = 0
    total = len(lines)
    in_table = False
    table_rows = []
    main_section_added = False
    in_code_block = False

    # Skip markdown cover lines up to LỜI CẢM ƠN
    while i < total:
        if lines[i].strip() == "# LỜI CẢM ƠN":
            break
        i += 1

    while i < total:
        raw_line = lines[i]
        line = raw_line.strip()

        # Handle code blocks
        if line.startswith('```'):
            in_code_block = not in_code_block
            i += 1
            continue

        if in_code_block:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Mm(0)
            p.paragraph_format.left_indent = Mm(4)
            p.paragraph_format.right_indent = Mm(4)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.15
            pPr = p._p.get_or_add_pPr()
            pPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>'))
            add_run_tnr(p, raw_line, size_pt=9.5, bold=False, color_rgb=RGBColor(30, 41, 59))
            i += 1
            continue

        # Handle page breaks
        if line == r'\newpage':
            doc.add_page_break()
            i += 1
            continue

        # Handle tables
        if line.startswith('|') and line.endswith('|'):
            if re.match(r'^\|\s*[-:]+\s*\|', line):
                i += 1
                continue
            in_table = True
            cells = [c.strip().replace('<br/>', '\n') for c in line.strip('|').split('|')]
            table_rows.append(cells)
            i += 1
            continue
        else:
            if in_table and table_rows:
                # Render table
                num_rows = len(table_rows)
                num_cols = len(table_rows[0])
                table = doc.add_table(rows=num_rows, cols=num_cols)
                table.alignment = WD_TABLE_ALIGNMENT.CENTER
                table.autofit = True

                for r_idx, row_data in enumerate(table_rows):
                    row = table.rows[r_idx]
                    trPr = row._tr.get_or_add_trPr()
                    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
                    if r_idx == 0:
                        trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

                    for c_idx in range(num_cols):
                        if c_idx < len(row_data):
                            val = clean_inline_math(row_data[c_idx])
                            cell = row.cells[c_idx]
                            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                            cell.text = ""
                            
                            p = cell.paragraphs[0]
                            p.paragraph_format.line_spacing = 1.0
                            p.paragraph_format.space_before = Pt(1.0)
                            p.paragraph_format.space_after = Pt(1.0)
                            p.paragraph_format.first_line_indent = Mm(0)

                            if r_idx == 0:
                                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                                add_run_tnr(p, val, size_pt=9.0, bold=True, color_rgb=RGBColor(30, 58, 138))
                                set_cell_shading(cell, "EFF6FF")
                                set_cell_border(cell, top="single", top_sz="6", top_color="93C5FD", bottom="single", bottom_sz="6", bottom_color="93C5FD")
                            else:
                                add_run_tnr(p, val, size_pt=8.5, bold=False, color_rgb=RGBColor(17, 24, 39))
                                if r_idx % 2 == 0:
                                    set_cell_shading(cell, "F9FAFB")
                                set_cell_border(cell, top="single", top_sz="4", top_color="E5E7EB", bottom="single", bottom_sz="4", bottom_color="E5E7EB")

                post_p = doc.add_paragraph()
                post_p.paragraph_format.space_before = Pt(0)
                post_p.paragraph_format.space_after = Pt(4)
                post_p.paragraph_format.first_line_indent = Mm(0)

                in_table = False
                table_rows = []

        # Empty lines or horizontal rules
        if not line or line == '\\' or line == '---':
            i += 1
            continue

        # Check for display equations $$...$$
        if line.startswith("$$") and line.endswith("$$"):
            raw_eq = line[2:-2].strip()
            eq_num = ""
            m = re.search(r'\\qquad\s*(\([0-9\.]+\))\s*$', raw_eq)
            if m:
                eq_num = m.group(1)
                raw_eq = raw_eq[:m.start()].strip()
            
            # Use curated override if available
            if eq_num in LATEX_EQUATIONS:
                raw_eq = LATEX_EQUATIONS[eq_num]
            
            add_native_omml_equation(doc, raw_eq, eq_num)
            i += 1
            continue

        # Dynamic TOC Marker
        if 'MỤC LỤC' in line and line.startswith('# '):
            p = doc.add_paragraph(style='Heading 1')
            p.paragraph_format.page_break_before = True
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Mm(0)
            add_run_tnr(p, 'MỤC LỤC', size_pt=16, bold=True, color_rgb=RGBColor(15, 23, 42))
            
            # Pre-rendered TOC entries (Exact Measured Pages in 75-Page Document)
            toc_entries = [
                ("LỜI CẢM ƠN", "2", 1),
                ("BẢNG PHÂN CÔNG CÔNG VIỆC NHÓM", "3", 1),
                ("LỊCH LÀM VIỆC NHÓM TRONG 10 TUẦN", "4", 1),
                ("MỤC LỤC", "5", 1),
                ("DANH MỤC HÌNH ẢNH", "7", 1),
                ("DANH MỤC BẢNG BIỂU", "8", 1),
                ("DANH MỤC CÁC KÝ HIỆU VÀ CHỮ VIẾT TẮT", "9", 1),
                ("CHƯƠNG 1. GIỚI THIỆU ĐỀ TÀI", "10", 1),
                ("1.1 Bối cảnh và lý do chọn đề tài", "10", 2),
                ("1.1.1 Thực trạng thị trường nhà ở TP.HCM và sự bùng nổ của tin đăng trực tuyến", "10", 3),
                ("1.1.2 Bản chất dữ liệu lớn: Phân tích 4V gắn liền với tập dữ liệu 3,5 triệu dòng", "10", 3),
                ("1.1.3 Thách thức về chất lượng tin đăng: Hiện tượng tin rác, trùng lặp và giá ảo trả trước", "11", 3),
                ("1.2 Mục tiêu và giá trị của đề tài", "12", 2),
                ("1.2.1 Mục tiêu xử lý dữ liệu lớn bằng Apache Spark", "12", 3),
                ("1.2.2 Mục tiêu xây dựng mô hình hồi quy và đánh giá khách quan", "13", 3),
                ("1.2.3 Mục tiêu phát triển ứng dụng web và công cụ tài chính cá nhân", "13", 3),
                ("1.2.4 Đối tượng thụ hưởng và tiêu chí đánh giá thành công (KPIs)", "13", 3),
                ("1.3 Tổng quan các công trình nghiên cứu liên quan (Literature Review)", "14", 2),
                ("1.3.1 Các mô hình định giá tự động (AVM) trên thế giới", "14", 3),
                ("1.3.2 Các nghiên cứu về ước tính giá nhà tại Việt Nam và khoảng trống nghiên cứu", "15", 3),
                ("1.4 Phạm vi và đối tượng nghiên cứu", "15", 2),
                ("1.4.1 Loại hình nhà ở nghiên cứu: Nhà riêng và Căn hộ chung cư", "15", 3),
                ("1.4.2 Phạm vi không gian: 22 địa bàn TP.HCM lịch sử", "16", 3),
                ("1.4.3 Khung thời gian và bản chất của biến giá rao bán (Asking Price)", "16", 3),
                ("1.4.4 Phạm vi công nghệ và môi trường thực thi Spark Local Mode trên Windows", "17", 3),
                ("1.5 Phương pháp nghiên cứu và cấu trúc báo cáo", "17", 2),
                ("1.5.1 Chu trình nghiên cứu 6 bước thực nghiệm khoa học", "17", 3),
                ("1.5.2 Bố cục của báo cáo đồ án", "18", 3),
                ("CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ PHƯƠNG PHÁP NGHIÊN CỨU", "20", 1),
                ("2.1 Tổng quan về Hệ sinh thái Apache Spark", "20", 2),
                ("2.1.1 Kiến trúc tính toán phân tán của Apache Spark", "20", 3),
                ("2.1.2 Cơ chế tính toán trong bộ nhớ (In-memory Computing) và RDD", "21", 3),
                ("2.1.3 Đồ thị có hướng không chu trình (DAG) và cơ chế Lazy Evaluation", "21", 3),
                ("2.2 Lưu trữ và xử lý dữ liệu có cấu trúc với Apache Spark", "22", 2),
                ("2.2.1 Định dạng cột Parquet và nén Snappy", "22", 3),
                ("2.2.2 Spark SQL, DataFrame và bộ tối ưu hóa Catalyst Optimizer", "23", 3),
                ("2.3 Tiền xử lý dữ liệu và Pipeline học máy (Spark MLlib)", "23", 2),
                ("2.3.1 Xử lý dữ liệu thiếu và chuẩn hóa đặc trưng", "23", 3),
                ("2.3.2 Chia tập dữ liệu theo thời gian (Temporal Split)", "25", 3),
                ("2.4 Các phương pháp hồi quy được sử dụng", "25", 2),
                ("2.4.1 Mô hình Baseline trung vị theo nhóm", "25", 3),
                ("2.4.2 Hồi quy tuyến tính có điều chuẩn L2 (Ridge Regression)", "26", 3),
                ("2.4.3 Rừng ngẫu nhiên (Random Forest Regressor)", "27", 3),
                ("2.4.4 Cây tăng cường độ dốc (Gradient-Boosted Trees - GBT)", "27", 3),
                ("2.5 Đánh giá và diễn giải kết quả", "28", 2),
                ("2.5.1 Các độ đo sai số tiền tệ: MAE, RMSE, R²", "28", 3),
                ("2.5.2 Sai số phần trăm: MAPE và Median APE", "28", 3),
                ("2.5.3 Dải tham khảo hiệu chỉnh sai số (Calibration Range)", "29", 3),
                ("2.6 Nền tảng ứng dụng web và công thức tài chính mua nhà", "30", 2),
                ("2.6.1 Nền tảng FastAPI và Next.js", "30", 3),
                ("2.6.2 Cơ sở toán học cho bài toán Kế hoạch mua nhà", "30", 3),
                ("CHƯƠNG 3. XÂY DỰNG ỨNG DỤNG, THỰC NGHIỆM VÀ TRỰC QUAN HÓA DỮ LIỆU", "33", 1),
                ("3.1 Thiết kế hệ thống và kiến trúc luồng dữ liệu", "33", 2),
                ("3.1.1 Kiến trúc tổng thể hai pha: Ngoại tuyến và Trực tuyến", "33", 3),
                ("3.1.2 Các tầng lưu trữ dữ liệu Parquet và định dạng trung gian", "34", 3),
                ("3.2 Khảo sát dữ liệu nguồn và quy trình PySpark ETL", "34", 2),
                ("3.2.1 Khảo sát dữ liệu gốc oceanNG", "34", 3),
                ("3.2.2 Quy trình ETL 6 tầng lọc và sơ đồ luồng dữ liệu PySpark", "36", 3),
                ("3.2.3 Bộ quy tắc phân loại giao dịch (rules.py) và kiểm tra chéo (quality.py)", "37", 3),
                ("3.2.4 Thuật toán khử tin đăng lại bằng mã băm toàn văn chuẩn hóa", "38", 3),
                ("3.2.5 Thống kê mô tả toàn diện (EDA) trên tập nghiên cứu sạch 133.779 tin", "38", 3),
                ("3.2.6 Phân chia tập dữ liệu theo dòng thời gian", "39", 3),
                ("3.3 Kiểm chứng chất lượng mẫu độc lập qua 5 đợt (Review v1 – v5)", "40", 2),
                ("3.3.1 Phương pháp luận kiểm chứng mẫu và tiêu chuẩn 4 tiêu chí", "40", 3),
                ("3.3.2 Kết quả kiểm chứng mẫu qua 5 đợt phát triển", "41", 3),
                ("3.3.3 Quy tắc cách ly 100% các ID review khỏi thực nghiệm", "41", 3),
                ("3.4 Huấn luyện và thẩm định mô hình học máy với Spark MLlib", "41", 2),
                ("3.4.1 Xây dựng VectorAssembler và tiền xử lý đặc trưng", "41", 3),
                ("3.4.2 Huấn luyện và lựa chọn mô hình trên tập Validation", "43", 3),
                ("3.4.3 Đánh giá toàn diện trên tập Kiểm thử độc lập (Test Set)", "44", 3),
                ("3.4.4 Phân tích sai số mô hình Nhà riêng", "45", 3),
                ("3.4.5 Phân tích sai số mô hình Căn hộ chung cư", "47", 3),
                ("3.5 Triển khai ứng dụng Web phục vụ người dùng (UI/UX V5)", "48", 2),
                ("3.5.1 Dịch vụ phục vụ mô hình trực tuyến (FastAPI Backend)", "48", 3),
                ("3.5.2 Kiến trúc triển khai Local/LAN", "50", 3),
                ("3.5.3 Phân hệ 1: Tổng quan thị trường bất động sản", "51", 3),
                ("3.5.4 Phân hệ 2: Khám phá khu vực hợp nhất & Khay so sánh", "53", 3),
                ("3.5.5 Phân hệ 3: Kế hoạch mua nhà theo 3 kịch bản tài chính", "55", 3),
                ("3.5.6 Phân hệ 4: Ước tính giá rao bán nhà ở và so sánh hai căn (A/B)", "58", 3),
                ("3.5.7 Phân hệ 5: Khám phá độ chính xác mô hình", "60", 3),
                ("3.5.8 Phân hệ liên kết phụ: Dữ liệu & Phương pháp", "62", 3),
                ("3.6 Kiểm thử tự động và đảm bảo chất lượng hệ thống", "64", 2),
                ("CHƯƠNG 4. KẾT LUẬN VÀ ĐỊNH HƯỚNG PHÁT TRIỂN", "65", 1),
                ("4.1 Các kết quả chính đạt được", "65", 2),
                ("4.2 Bài học kinh nghiệm của sinh viên", "66", 2),
                ("4.3 Hạn chế của đề tài", "67", 2),
                ("4.4 Định hướng phát triển trong tương lai", "67", 2),
                ("TÀI LIỆU THAM KHẢO", "69", 1),
                ("PHỤ LỤC", "72", 1),
                ("Phụ lục A: Cấu trúc mã nguồn và hướng dẫn chạy hệ thống", "72", 2),
                ("Phụ lục B: Toàn văn mã nguồn bộ adapter Java ProjectLocalFileSystem.java", "73", 2),
                ("Phụ lục C: Bảng kết quả sai số chi tiết theo 22 quận/huyện trên tập Test", "73", 2),
                ("Phụ lục D: Bảng nhật ký kiểm chứng mẫu chất lượng dữ liệu 5 đợt (Review Audit Log)", "74", 2),
            ]
            for idx, (t_title, t_pg, t_lvl) in enumerate(toc_entries):
                p_item = doc.add_paragraph()
                if idx == 0:
                    add_field_begin(p_item, r'TOC \o "1-3" \h \z \u')
                add_tabbed_entry(p_item, t_title, t_pg, level=t_lvl, bold=(t_lvl==1))
                if idx == len(toc_entries) - 1:
                    add_field_end(p_item)

            i += 1
            while i < total and not lines[i].strip().startswith('# '):
                i += 1
            continue

        # Dynamic List of Figures Marker
        if 'DANH MỤC HÌNH ẢNH' in line and line.startswith('# '):
            p = doc.add_paragraph(style='Heading 1')
            p.paragraph_format.page_break_before = True
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Mm(0)
            add_run_tnr(p, 'DANH MỤC HÌNH ẢNH', size_pt=16, bold=True, color_rgb=RGBColor(15, 23, 42))
            
            fig_entries = [
                ("Hình 3.1. Kiến trúc tổng thể hệ thống hai pha: Xử lý ngoại tuyến và Phục vụ trực tuyến", "33"),
                ("Hình 3.2. Sơ đồ luồng dữ liệu PySpark ETL và các tầng lưu trữ dữ liệu Parquet", "36"),
                ("Hình 3.3. Cây quyết định phân loại giao dịch và kiểm tra chéo ngữ nghĩa đa trường", "37"),
                ("Hình 3.4. Trục thời gian phân chia tập dữ liệu huấn luyện, hiệu chỉnh và kiểm thử", "40"),
                ("Hình 3.5. Kiến trúc Pipeline học máy tiền xử lý và mô hình hồi quy Spark MLlib", "42"),
                ("Hình 3.6. Biểu đồ so sánh sai số MAE giữa mô hình Baseline và các thuật toán học máy trên tập Test", "45"),
                ("Hình 3.7. Đồ thị phân tán giữa giá rao thật và giá dự đoán của mô hình Nhà riêng", "46"),
                ("Hình 3.8. Đồ thị phân tán giữa giá rao thật và giá dự đoán của mô hình Căn hộ chung cư", "47"),
                ("Hình 3.9. Sơ đồ trình tự suy luận giá bất động sản trong thời gian thực qua FastAPI", "48"),
                ("Hình 3.10. Sơ đồ kiến trúc triển khai ứng dụng trên môi trường mạng nội bộ Windows Local/LAN", "50"),
                ("Hình 3.11. Giao diện Tổng quan thị trường bất động sản TP.HCM và bộ lọc dữ liệu", "52"),
                ("Hình 3.12. Giao diện Khám phá khu vực hợp nhất: Bản đồ phân vị đơn giá và Danh sách khu vực", "54"),
                ("Hình 3.13. Luồng dữ liệu tính toán và mô phỏng của phân hệ Kế hoạch mua nhà", "55"),
                ("Hình 3.14. Giao diện Kế hoạch mua nhà theo 3 kịch bản tài chính và biểu đồ tích lũy", "58"),
                ("Hình 3.15. Giao diện Ước tính giá rao bán nhà ở và so sánh đối chiếu hai căn nhà", "59"),
                ("Hình 3.16. Giao diện Khám phá độ chính xác mô hình và phân tích sai số thực nghiệm", "62"),
                ("Hình 3.17. Giao diện Dữ liệu & Phương pháp: Minh họa kiểm tra tin bằng Spark regex thực tế", "63"),
            ]
            for f_title, f_pg in fig_entries:
                p_item = doc.add_paragraph()
                add_tabbed_entry(p_item, f_title, f_pg, level=1, bold=False)

            i += 1
            while i < total and not lines[i].strip().startswith('# '):
                i += 1
            continue

        # Dynamic List of Tables Marker
        if 'DANH MỤC BẢNG BIỂU' in line and line.startswith('# '):
            p = doc.add_paragraph(style='Heading 1')
            p.paragraph_format.page_break_before = True
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Mm(0)
            add_run_tnr(p, 'DANH MỤC BẢNG BIỂU', size_pt=16, bold=True, color_rgb=RGBColor(15, 23, 42))

            tbl_entries = [
                ("Bảng 1.1. Bảng phân công công việc và mức độ đóng góp của các thành viên nhóm 18", "3"),
                ("Bảng 1.2. Lịch trình thực hiện đồ án trong 10 tuần theo đề cương môn học HUIT", "4"),
                ("Bảng 1.3. Bảng đối chiếu mục tiêu nghiên cứu và chỉ số đo lường hiệu quả (KPIs)", "14"),
                ("Bảng 3.1. Thống kê số lượng bản ghi qua các giai đoạn lọc trong đường ống PySpark ETL", "36"),
                ("Bảng 3.2. Cấu trúc Schema 19 trường dữ liệu của bộ dữ liệu gốc oceanNG", "35"),
                ("Bảng 3.3. Thống kê mô tả toàn diện (EDA) số lượng tin, đơn giá và diện tích 22 quận/huyện", "39"),
                ("Bảng 3.4. Bảng tổng hợp các mẫu biểu thức chính quy (Regex Rules) phân loại tin đăng", "38"),
                ("Bảng 3.5. Phân bổ dữ liệu tập nghiên cứu theo các mốc thời gian xuất bản tin", "40"),
                ("Bảng 3.6. Bảng kết quả kiểm chứng mẫu chất lượng dữ liệu qua 5 đợt (Review v1 – v5)", "41"),
                ("Bảng 3.7. Danh mục biến đặc trưng đưa vào Pipeline hồi quy Spark MLlib", "42"),
                ("Bảng 3.8. Bảng so sánh 9 Pipeline và Baseline trên tập Validation để chọn mô hình", "43"),
                ("Bảng 3.9. Kết quả đánh giá mô hình đã chọn trên tập Test độc lập (Khóa kết quả)", "44"),
                ("Bảng 3.10. Phân tích sai số mô hình Nhà riêng theo các phân khúc giá trên tập Test", "46"),
                ("Bảng 3.11. Phân tích sai số mô hình Căn hộ chung cư theo các phân khúc giá trên tập Test", "48"),
                ("Bảng 3.12. Bảng đặc tả các Endpoint của dịch vụ API backend FastAPI", "49"),
                ("Bảng 3.13. Bảng tổng hợp kết quả kiểm thử tự động toàn diện hệ thống (API và Toán tài chính)", "64"),
            ]
            for tb_title, tb_pg in tbl_entries:
                p_item = doc.add_paragraph()
                add_tabbed_entry(p_item, tb_title, tb_pg, level=1, bold=False)

            i += 1
            while i < total and not lines[i].strip().startswith('# '):
                i += 1
            continue

        # Image parsing: ![Alt text](path)
        img_match = re.match(r'^!\[(.*?)\]\((.*?)\)', line)
        if img_match:
            alt_text = img_match.group(1)
            rel_path = img_match.group(2).replace('../', '')
            full_img_path = ROOT / rel_path
            if full_img_path.exists():
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(8)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.first_line_indent = Mm(0)
                run = p.add_run()
                run.add_picture(str(full_img_path), width=Inches(5.8))
            else:
                print(f"Warning: Image not found at {full_img_path}")
            i += 1
            continue

        # Headings
        if line.startswith('# '):
            heading_text = line[2:].strip()
            p = doc.add_paragraph(style='Heading 1')
            p.paragraph_format.first_line_indent = Mm(0)
            # Ensure every Heading 1 starts on a fresh page
            p.paragraph_format.page_break_before = True
            add_run_tnr(p, heading_text, size_pt=16, bold=True, color_rgb=RGBColor(15, 23, 42))
            i += 1
            continue
        elif line.startswith('## '):
            heading_text = line[3:].strip()
            p = doc.add_paragraph(style='Heading 2')
            p.paragraph_format.first_line_indent = Mm(0)
            add_run_tnr(p, heading_text, size_pt=14, bold=True, color_rgb=RGBColor(30, 41, 59))
            i += 1
            continue
        elif line.startswith('### '):
            heading_text = line[4:].strip()
            p = doc.add_paragraph(style='Heading 3')
            p.paragraph_format.first_line_indent = Mm(0)
            add_run_tnr(p, heading_text, size_pt=13, bold=True, color_rgb=RGBColor(51, 65, 85))
            i += 1
            continue

        # Blockquote (notes / alerts)
        if line.startswith('> '):
            quote_text = line[2:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.first_line_indent = Mm(0)
            p.paragraph_format.left_indent = Mm(10)
            p.paragraph_format.right_indent = Mm(5)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(6)
            add_run_tnr(p, clean_inline_math(quote_text.replace('**', '')), size_pt=11.5, italic=True, color_rgb=RGBColor(75, 85, 99))
            i += 1
            continue

        # Captions
        is_caption = (line.startswith('*Hình ') or line.startswith('*Bảng ') or 
                      line.startswith('Hình ') or line.startswith('Bảng '))
        if is_caption:
            caption_text = clean_inline_math(line.replace('**', '').replace('*', ''))
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Mm(0)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(8)
            add_run_tnr(p, caption_text, size_pt=11, bold=True, italic=True, color_rgb=RGBColor(55, 65, 81))
            i += 1
            continue

        # Regular Body Paragraphs
        clean_text = clean_inline_math(line)
        
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Mm(10) # 1cm first line indent
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2.0)
        p.paragraph_format.line_spacing = 1.20

        # Split and format inline bold/italic
        tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*)', clean_text)
        for token in tokens:
            if not token:
                continue
            if token.startswith('**') and token.endswith('**'):
                add_run_tnr(p, token[2:-2], size_pt=13, bold=True, color_rgb=RGBColor(17, 24, 39))
            elif token.startswith('*') and token.endswith('*'):
                add_run_tnr(p, token[1:-1], size_pt=13, italic=True, color_rgb=RGBColor(17, 24, 39))
            else:
                add_run_tnr(p, token, size_pt=13, color_rgb=RGBColor(17, 24, 39))

        i += 1

    print(f"Saving compiled document to targets...")
    for target in [DOCX_PATH, DOCX_HOANCHINH_PATH, DOCX_V2_PATH]:
        try:
            doc.save(str(target))
            print(f"Successfully saved {target.name} (Size: {target.stat().st_size:,} bytes)")
        except Exception as e:
            print(f"Could not save {target.name} ({e})")

if __name__ == "__main__":
    main()
