import sys
import os
import shutil
import json
from pathlib import Path
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path("d:/slider/real-estate-bigdata").resolve()
OUTPUT_PPTX_16 = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18_THUYET_TRINH_16SLIDES.pptx"
OUTPUT_PPTX_MAIN = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18_THUYET_TRINH.pptx"

prs = pptx.Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color Palette - Professional Academic Big Data
NAVY = RGBColor(30, 58, 138)          # #1E3A8A - Deep Navy Title
SLATE = RGBColor(15, 23, 42)          # #0F172A - Body text dark
GRAY_TEXT = RGBColor(71, 85, 105)     # #475569 - Secondary explanation
LIGHT_BG = RGBColor(248, 250, 252)    # #F8FAFC - Soft canvas
CARD_BG = RGBColor(255, 255, 255)     # #FFFFFF - Card fill
CARD_ALT_BG = RGBColor(241, 245, 249) # #F1F5F9 - Alternate card fill
LIGHT_GRAY = RGBColor(241, 245, 249)  # #F1F5F9 - Table alternate row
BORDER_COLOR = RGBColor(203, 213, 225)# #CBD5E1 - Clean border
BLUE_ACCENT = RGBColor(37, 99, 235)   # #2563EB - Tech Blue
ORANGE_ACCENT = RGBColor(217, 119, 6) # #D97706 - Focus Orange
GREEN_ACCENT = RGBColor(22, 163, 74)  # #16A34A - Success Green
WHITE = RGBColor(255, 255, 255)

BLANK_LAYOUT = prs.slide_layouts[6]

def set_slide_bg(slide, color=WHITE):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_header(slide, category, title, subtitle="", slide_num=1, total=16):
    set_slide_bg(slide, WHITE)
    
    # Category Pill
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.32))
    tf_c = cat_box.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_top = tf_c.margin_right = tf_c.margin_bottom = 0
    p_c = tf_c.paragraphs[0]
    p_c.text = category.upper()
    p_c.font.name = "Arial"
    p_c.font.size = Pt(10)
    p_c.font.bold = True
    p_c.font.color.rgb = BLUE_ACCENT
    
    # Main Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.72), Inches(11.7), Inches(0.55))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(21)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY
    
    # Subtitle
    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.32), Inches(11.7), Inches(0.35))
        tf_s = sub_box.text_frame
        tf_s.word_wrap = True
        tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
        p_s = tf_s.paragraphs[0]
        p_s.text = subtitle
        p_s.font.name = "Arial"
        p_s.font.size = Pt(11.5)
        p_s.font.color.rgb = GRAY_TEXT

    # Footer
    footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.02), Inches(11.7), Inches(0.3))
    tf_f = footer_box.text_frame
    tf_f.margin_left = tf_f.margin_top = tf_f.margin_right = tf_f.margin_bottom = 0
    p_f = tf_f.paragraphs[0]
    p_f.text = f"Đại học Công Thương TP.HCM (HUIT) — Nhóm 18 (14DHTH06)    |    Slide {slide_num}/{total}"
    p_f.font.name = "Arial"
    p_f.font.size = Pt(9)
    p_f.font.color.rgb = RGBColor(148, 163, 184)

def add_card(slide, left, top, width, height, bg_color=CARD_ALT_BG, border_color=BORDER_COLOR):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1)
    return shape

def add_speaker_notes(slide, notes_text):
    notes_slide = slide.notes_slide
    text_frame = notes_slide.notes_text_frame
    text_frame.text = notes_text

print("Creating 16-slide defense presentation combining best of both decks...")

# ==============================================================================
# SLIDE 1: BÌA BÁO CÁO ĐỒ ÁN
# ==============================================================================
s1 = prs.slides.add_slide(BLANK_LAYOUT)
set_slide_bg(s1, RGBColor(15, 23, 42))

add_card(s1, Inches(0.8), Inches(0.7), Inches(11.733), Inches(6.1), bg_color=RGBColor(30, 41, 59), border_color=RGBColor(51, 65, 85))

tb1 = s1.shapes.add_textbox(Inches(1.3), Inches(1.1), Inches(10.733), Inches(5.3))
tf1 = tb1.text_frame
tf1.word_wrap = True

p = tf1.paragraphs[0]
p.text = "BỘ CÔNG THƯƠNG — TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP. HỒ CHÍ MINH (HUIT)"
p.font.name = "Arial"
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = RGBColor(147, 197, 253)

p = tf1.add_paragraph()
p.text = "KHOA CÔNG NGHỆ THÔNG TIN — BÁO CÁO ĐỒ ÁN MÔN HỌC"
p.font.name = "Arial"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = RGBColor(191, 219, 254)
p.space_before = Pt(4)

p = tf1.add_paragraph()
p.text = "NHẬP MÔN DỮ LIỆU LỚN (BIG DATA)"
p.font.name = "Arial"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = RGBColor(251, 191, 36)
p.space_before = Pt(10)

p = tf1.add_paragraph()
p.text = "PHÂN TÍCH DỮ LIỆU TIN ĐĂNG VÀ XÂY DỰNG HỆ THỐNG ƯỚC TÍNH\nGIÁ RAO BÁN NHÀ Ở TẠI TP. HỒ CHÍ MINH BẰNG APACHE SPARK"
p.font.name = "Arial"
p.font.size = Pt(21)
p.font.bold = True
p.font.color.rgb = WHITE
p.space_before = Pt(12)

p = tf1.add_paragraph()
p.text = "Xử lý phân tán tập dữ liệu 3,53 triệu tin đăng bằng PySpark ETL, tối ưu hóa lưu trữ Parquet Snappy,\nhuấn luyện Pipeline học máy Spark MLlib và phục vụ suy luận thời gian thực qua FastAPI"
p.font.name = "Arial"
p.font.size = Pt(11)
p.font.color.rgb = RGBColor(203, 213, 225)
p.space_before = Pt(10)

p = tf1.add_paragraph()
p.text = "Giảng viên hướng dẫn:  Ngô Dương Hà           |   Lớp học phần: 14DHTH06 (Tiết 4 Thứ 5)\nThành viên 1: Lê Minh Hoài (MSSV: 2001230256)      |   Thành viên 2 (Trưởng nhóm): Nguyễn Hoàng Thành Tỷ (MSSV: 2001230872)"
p.font.name = "Arial"
p.font.size = Pt(11.5)
p.font.bold = True
p.font.color.rgb = RGBColor(147, 197, 253)
p.space_before = Pt(22)

add_speaker_notes(s1, "Kính chào Thầy Ngô Dương Hà cùng Quý Thầy Cô và các bạn. Hôm nay Nhóm 18 xin được báo cáo đồ án kết thúc môn Nhập môn Dữ liệu lớn với đề tài: 'Phân tích dữ liệu tin đăng và xây dựng hệ thống ước tính giá rao bán nhà ở tại TP.HCM bằng Apache Spark'. Nhóm gồm 2 thành viên: Lê Minh Hoài và Nguyễn Hoàng Thành Tỷ. Bài báo cáo hôm nay sẽ tập trung vào bản chất xử lý dữ liệu lớn bằng Apache Spark, quy trình làm sạch thực nghiệm 6 tầng, huấn luyện Pipeline học máy phân tán MLlib và đánh giá khách quan trên tập kiểm thử độc lập.")

# ==============================================================================
# SLIDE 2: BÀI TOÁN THỰC TẾ & THÁCH THỨC DỮ LIỆU
# ==============================================================================
s2 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s2, "Bối Cảnh & Bài Toán Thực Tế", "Thách Thức Chất Lượng Dữ Liệu Bất Động Sản Trực Tuyến", "Dữ liệu tin rao trực tuyến bị nhiễu loạn trầm trọng, không thể đưa trực tiếp vào mô hình học máy", 2)

cards_s2 = [
    ("Độ Lệch Giá Rao Bán", "Giá rao chào bán (Asking Price) không phản ánh giá chốt giao dịch thực tế do biên độ đàm phán 5 - 15% và tâm lý kê giá của người bán.", BLUE_ACCENT),
    ("Sai Nghiệp Vụ & Giá Ảo", "Môi giới đăng giá trả trước (30-50% nhận nhà) hoặc lẫn lộn tin cho thuê vào mục bán để tạo mồi nhử (bait-and-switch), làm méo mó biến mục tiêu.", ORANGE_ACCENT),
    ("Tin Đăng Trùng Lặp Hàng Loạt", "Nhiều môi giới đăng lại cùng 1 căn nhà với nhiều tiêu đề khác nhau hoặc spam up-top, làm bóp méo nghiêm trọng mật độ phân bố thị trường.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s2):
    x = Inches(0.8 + i * 4.0)
    add_card(s2, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s2.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Thách Thức 0{i+1}"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_before = Pt(8)
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(10)

add_speaker_notes(s2, "Ở Slide 2, nhóm trình bày 3 thách thức thực tế lớn nhất của dữ liệu tin đăng: Thứ nhất là độ lệch giữa giá rao và giá chốt; thứ hai là vấn nạn tin sai nghiệp vụ, môi giới đăng giá trả trước 500 triệu để câu khách cho căn nhà 3 tỷ; thứ ba là tin trùng lặp spam tràn lan. Nếu đưa thẳng dữ liệu thô này vào huấn luyện thì mô hình học máy chắc chắn sẽ học sai lệch hoàn toàn. Vì vậy, công đoạn làm sạch dữ liệu lớn là yếu tố sống còn của đề tài.")

# ==============================================================================
# SLIDE 3: THIẾT LẬP ĐỒ ÁN & PHẠM VI NGHIÊN CỨU
# ==============================================================================
s3 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s3, "Thiết Lập Đề Tài", "Phạm Vi Nghiên Cứu & Đặc Tính 4V Của Dữ Liệu Lớn", "Xác định rõ ràng ranh giới nghiên cứu có chủ đích để bài toán khả thi và chuẩn xác", 3)

cards_s3 = [
    ("2 Phân Khúc Nhà Ở", "Tập trung chuyên sâu vào Nhà riêng và Căn hộ chung cư. Tách biệt hai mô hình huấn luyện độc lập vì cơ chế định giá và mặt bằng hoàn toàn khác nhau.", BLUE_ACCENT),
    ("22 Địa Bàn TP.HCM", "Quy chiếu chuẩn hóa toàn bộ dữ liệu địa chỉ về 22 địa bàn quận, huyện và TP. Thủ Đức theo ranh giới hành chính lịch sử của TP. Hồ Chí Minh.", ORANGE_ACCENT),
    ("10 Tháng Thu Thập", "Dữ liệu được thu thập liên tục trong 10 tháng (từ tháng 06/2025 đến tháng 03/2026), hội tụ đầy đủ 4 tính chất Big Data: Volume (3,5M), Velocity, Variety và Veracity.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s3):
    x = Inches(0.8 + i * 4.0)
    add_card(s3, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s3.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Ranh Giới 0{i+1}"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_before = Pt(8)
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(10)

add_speaker_notes(s3, "Slide 3 nêu rõ phạm vi nghiên cứu có chủ đích: Nhóm tập trung vào 2 phân khúc có nhu cầu ở thực cao nhất là Nhà riêng và Căn hộ chung cư; quy chiếu về 22 địa bàn quận huyện TP.HCM trong giai đoạn 10 tháng từ 06/2025 đến 03/2026. Bộ dữ liệu hội tụ đủ 4V: Volume lớn (3,53 triệu dòng), Velocity sinh dữ liệu liên tục 24/7, Variety đa dạng loại hình và Veracity với tỷ lệ rác hơn 90%.")

# ==============================================================================
# SLIDE 4: SÀNG LỌC DỮ LIỆU QUY MÔ LỚN (PHỄU DỮ LIỆU HÌNH 3.2)
# ==============================================================================
s4 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s4, "Quy Trình PySpark ETL", "Sàng Lọc Dữ Liệu Quy Mô Lớn: Phễu Lọc 6 Tầng (Hình 3.2)", "Từ 3,53 triệu tin thô toàn quốc qua 6 tầng lọc chọn lọc 133.779 bản ghi sạch tinh khiết", 4)

fig_path = ROOT / "artifacts/figures/s02_data_funnel_flow.png"
if fig_path.exists():
    s4.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.85), width=Inches(11.73))

add_speaker_notes(s4, "Tại Slide 4 (Hình 3.2): Đây là phễu lọc dữ liệu PySpark ETL 6 tầng của nhóm. Từ 3.500.744 tin thô toàn quốc, sau khi lọc địa bàn TP.HCM còn 1.357.526 tin; sau khi lọc đúng 2 phân khúc Nhà riêng và Căn hộ còn 1.122.870 tin; lọc ngưỡng vật lý và đơn giá còn 452.190 tin; và sau khi băm SHA-256 khử trùng lặp toàn văn, nhóm thu được tập Cohort sạch chuẩn core_v1 gồm 133.779 tin. Tỷ lệ giữ lại đạt 3,82%, đảm bảo dữ liệu tinh khiết để làm học máy.")

# ==============================================================================
# SLIDE 5: ĐƯỜNG ỐNG PYSPARK ETL & CÂY QUYẾT ĐỊNH REGEX (HÌNH 3.3)
# ==============================================================================
s5 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s5, "Quy Trình PySpark ETL", "Tầng 1 & 2: Cây Quyết Định Phân Loại Regex (Hình 3.3)", "Xây dựng module rules.py chuẩn hóa loại hình giao dịch và loại bỏ tin cho thuê, đất nền", 5)

fig_path = ROOT / "artifacts/figures/s03_rule_decision_tree.png"
if fig_path.exists():
    s5.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.85), width=Inches(11.73))

add_speaker_notes(s5, "Slide 5 minh họa cây quyết định Regex trong module rules.py (Hình 3.3). PySpark kiểm tra tiêu đề và mô tả: Nếu khớp từ khóa 'cho thuê', 'sang nhượng', 'đất nền' hoặc 'mua bán nhà xưởng' thì lập tức loại bỏ. Chỉ các tin khớp chính xác cấu trúc 'bán nhà riêng' hoặc 'bán căn hộ chung cư' mới được đi tiếp vào phễu lọc nghiệp vụ tiếp theo.")

# ==============================================================================
# SLIDE 6: KIỂM SOÁT DỮ LIỆU & KHỬ TRÙNG LẶP SHA-256
# ==============================================================================
s6 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s6, "Kiểm Soát Chất Lượng Dữ Liệu", "Tầng 3–5: Ngưỡng Vật Lý & Khử Trùng Lặp Bằng Mã Băm SHA-256", "Loại bỏ triệt để tin mồi nhử giá ảo và khử trùng lặp tin đăng lại bằng hàm cửa sổ Spark", 6)

cards_s6 = [
    ("Lọc Ngưỡng Vật Lý (Tầng 3)", "• Diện tích: 10m² ≤ Area ≤ 1.000m²\n• Tổng giá rao: 300 triệu ≤ Price ≤ 100 tỷ\n• Đơn giá sàn: 8 triệu/m² ≤ Price/m² ≤ 800 triệu/m²\nLoại bỏ tin ghi giá 500 triệu cho căn nhà 100m² ở Quận 1.", BLUE_ACCENT),
    ("Khử Trùng Lặp SHA-256 (Tầng 5)", "Ghép các trường cốt lõi thành canonical string:\n`{district}_{ward}_{type}_{area}_{price}`\nBăm mã hóa một chiều SHA-256 (64 ký tự hex). Dùng `Window.partitionBy('Signature', 'month')` lọc giữ bản ghi đầu tiên.", ORANGE_ACCENT),
    ("Tập Nghiên Cứu Chuẩn core_v1", "• Tổng số tin sạch: 133.779 bản ghi\n• Nhà riêng: 19.467 tin (14,55%)\n• Căn hộ chung cư: 114.312 tin (85,45%)\nĐộ tin cậy kiểm chứng mẫu đạt 98,0% (Wilson Score CI).", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s6):
    x = Inches(0.8 + i * 4.0)
    add_card(s6, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s6.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Cơ Chế 0{i+1}"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_before = Pt(8)
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(11.5)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(8)

add_speaker_notes(s6, "Slide 6 chi tiết hóa khâu kiểm soát chất lượng: Tầng 3 và 4 áp đặt khung lọc vật lý thực tế: diện tích từ 10 đến 1.000m2, giá từ 300 triệu đến 100 tỷ và đơn giá từ 8 đến 800 triệu/m2. Bất kỳ tin nào giá 500 triệu ở trung tâm sẽ bị phát hiện là giá cọc và loại bỏ ngay. Ở Tầng 5, nhóm băm SHA-256 chuỗi canonical và dùng Spark Window để khử sạch tin trùng lặp, thu về 133.779 tin sạch với tỷ lệ kiểm chứng đạt 98%.")

# ==============================================================================
# SLIDE 7: KIẾN TRÚC TỔNG THỂ HAI PHA (HÌNH 3.1)
# ==============================================================================
s7 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s7, "Kiến Trúc Kỹ Thuật Hệ Thống", "Kiến Trúc Hai Pha: Offline Batch Training vs Online Serving (Hình 3.1)", "Tách biệt hoàn toàn luồng tính toán nặng của Spark với luồng phục vụ người dùng độ trễ thấp", 7)

fig_path = ROOT / "artifacts/figures/s01_system_architecture.png"
if fig_path.exists():
    s7.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.85), width=Inches(11.73))

add_speaker_notes(s7, "Slide 7 trình bày Kiến trúc hai pha của hệ thống (Hình 3.1): Pha Ngoại tuyến (Offline Phase) sử dụng Apache Spark để xử lý lô 3,5 triệu dòng dữ liệu từ Parquet Snappy, thực hiện ETL 6 tầng và huấn luyện mô hình MLlib; sau đó xuất các artifact trọng số nhẹ. Pha Trực tuyến (Online Phase) sử dụng FastAPI nạp sẵn trọng số vào RAM để phản hồi yêu cầu định giá trong 0,45 giây mà không cần khởi động lại cụm Spark.")

# ==============================================================================
# SLIDE 8: THIẾT KẾ THỰC NGHIỆM: TEMPORAL SPLIT (HÌNH 3.4)
# ==============================================================================
s8 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s8, "Thiết Kế Thực Nghiệm Học Máy", "Phân Chia Dữ Liệu Theo Chuỗi Thời Gian (Temporal Split - Hình 3.4)", "Tuyệt đối không trộn ngẫu nhiên dữ liệu tương lai vào quá khứ để tránh rò rỉ thông tin", 8)

fig_path = ROOT / "artifacts/figures/s04_temporal_split.png"
if fig_path.exists():
    s8.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.85), width=Inches(11.73))

add_speaker_notes(s8, "Sang phần Machine Learning ở Slide 8 (Hình 3.4): Nhóm tuân thủ nghiêm ngặt kỹ thuật Temporal Split: Dữ liệu quá khứ từ 06–11/2025 (78.048 bản ghi, chiếm 58%) dùng làm tập Huấn luyện; tháng 12/2025 (17.886 bản ghi, chiếm 13%) làm tập Hiệu chỉnh Validation; và 3 tháng tương lai từ 01–03/2026 (37.845 bản ghi, chiếm 28%) được giữ riêng hoàn toàn làm tập Test kiểm thử độc lập.")

# ==============================================================================
# SLIDE 9: PIPELINE SPARK MLLIB & HỒI QUY RIDGE (HÌNH 3.5)
# ==============================================================================
s9 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s9, "Thiết Kế Mô Hình Học Máy", "Pipeline Học Máy Phân Tán (Spark MLlib - Hình 3.5) & Điều Chuẩn L2", "Đóng gói toàn bộ chuỗi biến đổi đặc trưng và thuật toán Hồi quy tuyến tính có điều chuẩn Ridge", 9)

fig_path = ROOT / "artifacts/figures/s05_mllib_pipeline.png"
if fig_path.exists():
    s9.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.85), width=Inches(11.73))

add_speaker_notes(s9, "Slide 9 mô tả Pipeline học máy Spark MLlib (Hình 3.5): Dữ liệu đi qua Imputer điền khuyết bằng trung vị, StringIndexer và OneHotEncoder mã hóa quận huyện, VectorAssembler tổng hợp vector và StandardScaler chuẩn hóa trước khi đưa vào Hồi quy Ridge. Nhóm áp dụng điều chuẩn L2 để triệt tiêu hiện tượng đa cộng tuyến giữa diện tích và số phòng ngủ, đảm bảo nghiệm giải tích ổn định.")

# ==============================================================================
# SLIDE 10: ĐÁNH GIÁ & LỰA CHỌN MÔ HÌNH TRÊN VALIDATION
# ==============================================================================
s10 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s10, "Đánh Giá Thực Nghiệm", "So Sánh 9 Pipeline Thực Nghiệm Trên Tập Hiệu Chỉnh (Validation)", "Thực nghiệm đối chiếu để lựa chọn cấu hình mô hình tối ưu nhất cho từng phân khúc", 10)

val_table = [
    ("Mô hình thực nghiệm", "Loại hình áp dụng", "Thuật toán học máy", "MAE (Tỷ VND)", "RMSE (Tỷ VND)", "Đánh giá lựa chọn"),
    ("Baseline Median", "Nhà riêng", "Trung vị theo nhóm quận", "3,828", "8,143", "Mốc tham chiếu cơ sở"),
    ("house_lr (Ridge L2)", "Nhà riêng", "Linear Regression (L2)", "2,757", "9,866", "CHỌN (MAE thấp nhất, ổn định)"),
    ("house_rf", "Nhà riêng", "Random Forest Regressor", "3,124", "10,210", "Loại (MAE cao hơn LR 13%)"),
    ("house_gbt", "Nhà riêng", "Gradient-Boosted Trees", "2,980", "9,950", "Loại (Chi phí suy luận cao)"),
    ("Baseline Median", "Căn hộ", "Trung vị theo nhóm quận", "2,852", "27,243", "Mốc tham chiếu cơ sở"),
    ("apartment_lr (Ridge L2)", "Căn hộ", "Linear Regression (L2)", "1,503", "43,313", "CHỌN (MAE thấp nhất, tối ưu)"),
    ("apartment_rf", "Căn hộ", "Random Forest Regressor", "1,890", "44,120", "Loại (Overfitting dữ liệu thưa)"),
    ("apartment_gbt", "Căn hộ", "Gradient-Boosted Trees", "1,675", "43,890", "Loại (Suy luận online chậm)")
]
tbl_shape = s10.shapes.add_table(len(val_table), 6, Inches(0.8), Inches(1.9), Inches(11.73), Inches(4.7))
tbl = tbl_shape.table
tbl.columns[0].width = Inches(2.2)
tbl.columns[1].width = Inches(1.4)
tbl.columns[2].width = Inches(2.5)
tbl.columns[3].width = Inches(1.4)
tbl.columns[4].width = Inches(1.4)
tbl.columns[5].width = Inches(2.83)
for r_idx, row in enumerate(val_table):
    for c_idx, val in enumerate(row):
        cell = tbl.cell(r_idx, c_idx)
        cell.text = val
        p = cell.text_frame.paragraphs[0]
        p.font.name = "Arial"
        if r_idx == 0:
            p.font.bold = True
            p.font.size = Pt(10.5)
            p.font.color.rgb = WHITE
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY
        elif "CHỌN" in val or r_idx in [2, 6]:
            p.font.bold = True
            p.font.size = Pt(10)
            p.font.color.rgb = NAVY
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(220, 252, 231)
        else:
            p.font.size = Pt(10)
            p.font.color.rgb = SLATE
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else LIGHT_GRAY

add_speaker_notes(s10, "Ở Slide 10, nhóm đối chiếu 9 Pipeline trên tập Validation: Với Nhà riêng, mô hình Linear Regression có điều chuẩn L2 đạt MAE thấp nhất là 2,757 tỷ; với Căn hộ, MAE đạt 1,503 tỷ. Random Forest và GBT tuy phức tạp hơn nhưng trên dữ liệu one-hot thưa lại dễ bị quá khớp cục bộ và suy luận chậm. Do đó, Hồi quy Ridge L2 được chọn chính thức vì cân bằng hoàn hảo giữa độ chính xác và tốc độ.")

# ==============================================================================
# SLIDE 11: ĐÁNH GIÁ TRÊN TẬP TEST ĐỘC LẬP (HÌNH 3.6)
# ==============================================================================
s11 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s11, "Đánh Giá Thực Nghiệm", "Đánh Giá Trên Tập Kiểm Thử Độc Lập (Test Set - Hình 3.6)", "Khóa kết quả khách quan: MAE Căn hộ giảm 58,47% và Nhà riêng giảm 36,73% so với Baseline", 11)

fig_path = ROOT / "artifacts/figures/model_test_mae.png"
if fig_path.exists():
    s11.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.85), width=Inches(11.73))

add_speaker_notes(s11, "Slide 11 báo cáo kết quả trên tập Kiểm thử độc lập (Test Set) gồm 37.845 tin chưa từng thấy trong lúc học: Sai số MAE của Căn hộ giảm từ 3,36 tỷ xuống 1,39 tỷ đồng (tương ứng mức giảm vượt trội 58,47%); sai số MAE của Nhà riêng giảm từ 4,66 tỷ xuống 2,95 tỷ đồng (giảm 36,73%). Hệ số xác định R2 đạt 0,740, chứng minh mô hình khái quát hóa rất tốt.")

# ==============================================================================
# SLIDE 12: PHÂN TÍCH SAI SỐ & SCATTER PLOTS (HÌNH 3.7 & 3.8)
# ==============================================================================
s12 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s12, "Đánh Giá Thực Nghiệm", "Phân Tích Sai Số Thực Nghiệm: Đồ Thị Phân Tán (Hình 3.7 & 3.8)", "Tương quan bám sát đường chéo 45 độ lý tưởng giữa Giá rao thực tế và Giá dự đoán", 12)

fig_house = ROOT / "artifacts/figures/scatter_house.png"
fig_apt = ROOT / "artifacts/figures/scatter_apartment.png"
if fig_house.exists():
    s12.shapes.add_picture(str(fig_house), Inches(0.8), Inches(1.95), width=Inches(5.6))
if fig_apt.exists():
    s12.shapes.add_picture(str(fig_apt), Inches(6.8), Inches(1.95), width=Inches(5.6))

add_speaker_notes(s12, "Tại Slide 12: Đồ thị phân tán Scatter Plot cho thấy các điểm dữ liệu bám rất sát đường chéo 45 độ ở phân khúc nhà ở phổ thông từ 2 đến 7 tỷ đồng. Ở phân khúc trên 15 tỷ, biên độ sai số có xu hướng giãn rộng hơn do tài sản cao cấp phụ thuộc nhiều vào nội thất xa xỉ và yếu tố phong thủy mà dữ liệu tin đăng chưa thể hiện hết, hoàn toàn phù hợp với thực tế thị trường.")

# ==============================================================================
# SLIDE 13: DIỄN GIẢI MÔ HÌNH & PHẠM VI SỬ DỤNG
# ==============================================================================
s13 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s13, "Diễn Giải & Trách Nhiệm Khoa Học", "Diễn Giải Kết Quả & Phạm Vi Ứng Dụng Thực Tiễn", "Định vị sản phẩm có trách nhiệm: Cung cấp giá rao tham khảo, không thay thế thẩm định pháp lý", 13)

cards_s13 = [
    ("Giá Tham Khảo Thị Trường", "Đầu ra của hệ thống là ước tính giá chào bán tham khảo (Automated Valuation Model - AVM) dựa trên đặc trưng tin đăng; tuyệt đối không đồng nhất với giá giao dịch công chứng thuế.", BLUE_ACCENT),
    ("Biến Động Theo Phân Khúc", "Mô hình đạt độ tin cậy rất cao ở phân khúc căn hộ và nhà phố phổ thông. Sai số có thể lớn hơn ở các bất động sản siêu sang, biệt thự hoặc các tin bị thiếu thông tin hẻm.", ORANGE_ACCENT),
    ("Khuyến Nghị Sử Dụng", "Người mua nhà dùng dải giá mô hình để phát hiện tin mồi nhử ảo, đối chiếu tương quan khu vực và kết hợp với bài toán mô phỏng khoản vay tài chính để lập kế hoạch mua nhà an toàn.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s13):
    x = Inches(0.8 + i * 4.0)
    add_card(s13, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s13.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Nguyên Tắc 0{i+1}"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_before = Pt(8)
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(10)

add_speaker_notes(s13, "Slide 13 thể hiện tính trung thực khoa học của nhóm: Nhóm nhấn mạnh đầu ra của hệ thống chỉ là giá rao tham khảo AVM để người dùng không bị lừa bởi tin mồi nhử, không phải chứng thư định giá pháp lý. Nhóm chủ động chỉ ra các phân khúc có sai số cao hơn và khuyến nghị người dùng kết hợp giá tham khảo này với công cụ tính toán lãi vay ngân hàng để ra quyết định an cư an toàn.")

# ==============================================================================
# SLIDE 14: KIẾN TRÚC TRIỂN KHAI & PHỤC VỤ TRỰC TUYẾN
# ==============================================================================
s14 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s14, "Triển Khai & Web Serving", "Kiến Trúc Triển Khai Hệ Thống & Phục Vụ Thời Gian Thực", "Hệ thống ba thành phần: Giao diện Next.js 15, FastAPI Serving và PySpark Engine", 14)

cards_s14 = [
    ("Giao Diện Next.js 15 (UI V5)", "Giao diện người dùng hiện đại, responsive, tích hợp bản đồ số 22 quận huyện TP.HCM, so sánh giá A/B và công cụ lập kế hoạch mua nhà theo 3 kịch bản tài chính.", BLUE_ACCENT),
    ("Dịch Vụ FastAPI Trực Tuyến", "Tải sẵn ma trận trọng số w đã được Spark huấn luyện vào RAM. Tiếp nhận request, tính toán dot-product tức thì trong 0,45 giây, phản hồi dải giá ngay lập tức.", ORANGE_ACCENT),
    ("Cơ Chế Khóa Luồng An Toàn", "Tầng Serving áp dụng cơ chế khóa đơn luồng (`lock.acquire`) và nạp Java adapter tùy biến (`ProjectLocalFileSystem`), bảo đảm hệ thống chạy ổn định tuyệt đối trên Windows.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s14):
    x = Inches(0.8 + i * 4.0)
    add_card(s14, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s14.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Tầng 0{i+1}"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_before = Pt(8)
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(10)

add_speaker_notes(s14, "Slide 14 giới thiệu kiến trúc triển khai 3 thành phần: Người dùng thao tác trên Next.js 15; FastAPI tiếp nhận thông tin và thực hiện suy luận trong 0,45 giây bằng các trọng số đã được Spark huấn luyện sẵn. Cơ chế khóa đơn luồng bảo vệ bộ nhớ JVM, giúp hệ thống phục vụ trực tuyến cực kỳ ổn định trên môi trường Windows.")

# ==============================================================================
# SLIDE 15: KIỂM THỬ TOÀN DIỆN & BẢO ĐẢM CHẤT LƯỢNG
# ==============================================================================
s15 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s15, "Đảm Bảo Chất Lượng", "Kiểm Thử Tự Động Toàn Diện: 116/116 Test Cases Đạt 100% PASS", "Hệ thống kiểm thử tự động Pytest bảo đảm tính chính xác toán học và độ ổn định của API", 15)

cards_s15 = [
    ("41 Kiểm Thử API FastAPI", "Kiểm tra toàn diện các endpoint dự đoán giá, đối chiếu schema dữ liệu đầu vào Pydantic, bảo đảm trả mã trạng thái 200 OK và kiểm soát ngoại lệ 422 Unprocessable.", BLUE_ACCENT),
    ("63 Kiểm Thử Nghiệp Vụ Tài Chính", "Xác thực độc lập độ chính xác tuyệt đối của công thức tính lãi suất niên kim (Amortization), hệ số nợ trên thu nhập DTI và lịch trả nợ 3 kịch bản tài chính.", ORANGE_ACCENT),
    ("12 Kiểm Thử Schema Parquet", "Kiểm tra tính nhất quán của cấu trúc cột nén Parquet, kiểu dữ liệu Spark DataFrame và độ chính xác của các khóa băm SHA-256 qua các tầng ETL.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s15):
    x = Inches(0.8 + i * 4.0)
    add_card(s15, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s15.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Bộ Test 0{i+1}"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_before = Pt(8)
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(10)

add_speaker_notes(s15, "Slide 15 báo cáo minh chứng chất lượng triển khai với bộ kiểm thử tự động 116/116 test cases đạt 100% PASS: gồm 41 test API FastAPI, 63 test nghiệp vụ tính toán tài chính và 12 test cấu trúc schema Parquet. Nhóm đã chuẩn bị sẵn log và test suite tự động để chứng minh với Hội đồng khi được yêu cầu.")

# ==============================================================================
# SLIDE 16: HẠN CHẾ, HƯỚNG PHÁT TRIỂN & KẾT LUẬN (Q&A)
# ==============================================================================
s16 = prs.slides.add_slide(BLANK_LAYOUT)
set_slide_bg(s16, RGBColor(15, 23, 42))

add_card(s16, Inches(0.8), Inches(0.7), Inches(11.733), Inches(6.1), bg_color=RGBColor(30, 41, 59), border_color=RGBColor(51, 65, 85))

tb16 = s16.shapes.add_textbox(Inches(1.2), Inches(1.0), Inches(10.933), Inches(5.5))
tf16 = tb16.text_frame
tf16.word_wrap = True

p = tf16.paragraphs[0]
p.text = "TỔNG KẾT ĐỒ ÁN & HƯỚNG PHÁT TRIỂN TƯƠNG LAI"
p.font.name = "Arial"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = RGBColor(56, 189, 248)

p = tf16.add_paragraph()
p.text = "KẾT LUẬN: ĐỀ TÀI ĐÃ LÀM CHỦ TRỌN VẸN CÔNG NGHỆ DỮ LIỆU LỚN"
p.font.name = "Arial"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = WHITE
p.space_before = Pt(8)

p = tf16.add_paragraph()
p.text = "• Đã xử lý phân tán 3,53 triệu bản ghi thô và chuẩn hóa thành 133.779 tin đăng sạch bằng PySpark ETL 6 tầng.\n• Mô hình Ridge L2 huấn luyện trên Spark MLlib giảm sai số MAE vượt trội 58,47% (Căn hộ) và 36,73% (Nhà riêng).\n• Triển khai phục vụ trực tuyến tức thì (0,45s) qua FastAPI và giao diện tra cứu trực quan Next.js 15."
p.font.name = "Arial"
p.font.size = Pt(11.5)
p.font.color.rgb = RGBColor(226, 232, 240)
p.space_before = Pt(8)

p = tf16.add_paragraph()
p.text = "GIỚI HẠN & HƯỚNG MỞ RỘNG TƯƠNG LAI"
p.font.name = "Arial"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = RGBColor(251, 191, 36)
p.space_before = Pt(14)

p = tf16.add_paragraph()
p.text = "• Hạn chế: Dữ liệu dựa trên giá chào bán; thực nghiệm trên Spark Local Mode; thiếu thông tin vị trí hẻm.\n• Hướng tương lai: Ứng dụng NLP (PhoBERT) trích xuất sâu đặc trưng từ văn bản mô tả; mở rộng lên cụm Spark Cloud."
p.font.name = "Arial"
p.font.size = Pt(11)
p.font.color.rgb = RGBColor(203, 213, 225)
p.space_before = Pt(6)

p = tf16.add_paragraph()
p.text = "XIN CHÂN THÀNH CẢM ƠN THẦY VÀ CÁC BẠN ĐÃ LẮNG NGHE! NHÓM 18 SẴN SÀNG TRẢ LỜI CÂU HỎI (Q&A)"
p.font.name = "Arial"
p.font.size = Pt(12.5)
p.font.bold = True
p.font.color.rgb = RGBColor(74, 222, 128)
p.space_before = Pt(16)

add_speaker_notes(s16, "Kết lại bài thuyết trình, Nhóm 18 xin khẳng định đề tài đã giải quyết trọn vẹn bài toán Dữ liệu lớn: làm sạch thành công 3,5 triệu tin đăng, xây dựng Pipeline học máy Spark MLlib cải thiện sai số 58% và phục vụ người dùng qua Web thời gian thực. Hướng đi tiếp theo là áp dụng mô hình ngôn ngữ PhoBERT để bóc tách thông tin hẻm. Nhóm xin gửi lời cảm ơn chân thành đến Thầy Ngô Dương Hà cùng Quý Thầy Cô và các bạn. Chúng em xin kính mời Thầy Cô đặt câu hỏi để nhóm có cơ hội làm rõ hơn các chi tiết kỹ thuật.")

# Save PowerPoint Files
prs.save(str(OUTPUT_PPTX_16))
print(f"Successfully generated 16-slide PPTX: {OUTPUT_PPTX_16.name}")

# Also try to overwrite main presentation if unlocked
try:
    prs.save(str(OUTPUT_PPTX_MAIN))
    print(f"Successfully updated main PPTX: {OUTPUT_PPTX_MAIN.name}")
except Exception as e:
    print(f"Notice: Main PPTX is currently open, 16-slide version saved to {OUTPUT_PPTX_16.name}")

print("\nFINISH: 16-slide unified defense presentation ready!")
