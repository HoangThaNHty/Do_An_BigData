import sys
import os
from pathlib import Path
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path("d:/slider/real-estate-bigdata").resolve()
OUTPUT_PPTX = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18_THUYET_TRINH.pptx"

prs = pptx.Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Styling Palette - Exactly matching Bigdata_BCTT.pptx
NAVY = RGBColor(30, 58, 138)         # #1E3A8A - Deep Navy Primary Title
SLATE = RGBColor(15, 23, 42)         # #0F172A - Body text dark
GRAY_TEXT = RGBColor(71, 85, 105)    # #475569 - Secondary explanation
LIGHT_BG = RGBColor(248, 250, 252)   # #F8FAFC - Soft canvas
CARD_BG = RGBColor(255, 255, 255)    # #FFFFFF - Card background
CARD_ALT_BG = RGBColor(241, 245, 249)# #F1F5F9 - Alternate card fill
LIGHT_GRAY = RGBColor(241, 245, 249) # #F1F5F9 - Table alternate row fill
BORDER_COLOR = RGBColor(203, 213, 225) # #CBD5E1 - Clean border
BLUE_ACCENT = RGBColor(37, 99, 235)  # #2563EB - Tech Blue
ORANGE_ACCENT = RGBColor(217, 119, 6)# #D97706 - Focus Orange
GREEN_ACCENT = RGBColor(22, 163, 74) # #16A34A - Success Green
WHITE = RGBColor(255, 255, 255)
BLANK_LAYOUT = prs.slide_layouts[6]

def set_slide_background(slide, color=WHITE):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_header(slide, category, title, subtitle="", slide_num=1, total=31):
    set_slide_background(slide, WHITE)
    
    # Category Pill Badge
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.35))
    tf_cat = cat_box.text_frame
    tf_cat.word_wrap = True
    tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
    p_cat = tf_cat.paragraphs[0]
    p_cat.text = category.upper()
    p_cat.font.name = "Arial"
    p_cat.font.size = Pt(10)
    p_cat.font.bold = True
    p_cat.font.color.rgb = BLUE_ACCENT
    
    # Main Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.7), Inches(0.55))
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
        sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.35), Inches(11.7), Inches(0.35))
        tf_s = sub_box.text_frame
        tf_s.word_wrap = True
        tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
        p_s = tf_s.paragraphs[0]
        p_s.text = subtitle
        p_s.font.name = "Arial"
        p_s.font.size = Pt(11.5)
        p_s.font.color.rgb = GRAY_TEXT

    # Footer
    footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.0), Inches(11.7), Inches(0.3))
    tf_f = footer_box.text_frame
    tf_f.margin_left = tf_f.margin_top = tf_f.margin_right = tf_f.margin_bottom = 0
    p_f = tf_f.paragraphs[0]
    p_f.text = f"Đồ Án Nhập Môn Dữ Liệu Lớn — Nhóm 18 (HUIT 2026)    |    Slide {slide_num}/{total}"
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

print("Creating 31 theory-focused slides strictly following Bigdata_BCTT.pptx structure...")

# ==============================================================================
# SLIDE 1: BÌA ĐỀ TÀI
# ==============================================================================
s1 = prs.slides.add_slide(BLANK_LAYOUT)
set_slide_background(s1, RGBColor(15, 23, 42)) # Deep Slate Dark Background

add_card(s1, Inches(1.0), Inches(0.9), Inches(11.333), Inches(5.7), bg_color=RGBColor(30, 41, 59), border_color=RGBColor(51, 65, 85))

tb1 = s1.shapes.add_textbox(Inches(1.5), Inches(1.3), Inches(10.333), Inches(4.9))
tf1 = tb1.text_frame
tf1.word_wrap = True

p = tf1.paragraphs[0]
p.text = "BỘ CÔNG THƯƠNG — TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP. HỒ CHÍ MINH (HUIT)"
p.font.name = "Arial"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = RGBColor(148, 163, 184)

p = tf1.add_paragraph()
p.text = "KHOA CÔNG NGHỆ THÔNG TIN — BÁO CÁO ĐỒ ÁN MÔN HỌC"
p.font.name = "Arial"
p.font.size = Pt(12)
p.font.color.rgb = RGBColor(148, 163, 184)

p = tf1.add_paragraph()
p.text = "NHẬP MÔN DỮ LIỆU LỚN (BIG DATA)"
p.font.name = "Arial"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = RGBColor(56, 189, 248) # Cyan Accent
p.space_before = Pt(14)

p = tf1.add_paragraph()
p.text = "PHÂN TÍCH DỮ LIỆU TIN ĐĂNG VÀ XÂY DỰNG HỆ THỐNG ƯỚC TÍNH GIÁ RAO BÁN NHÀ Ở TẠI TP. HỒ CHÍ MINH BẰNG APACHE SPARK"
p.font.name = "Arial"
p.font.size = Pt(21)
p.font.bold = True
p.font.color.rgb = WHITE
p.space_before = Pt(8)

p = tf1.add_paragraph()
p.text = "Giảng viên hướng dẫn: ThS. Phan Thị Ngọc Mai\nLớp học phần: 14DHTH06\nNhóm sinh viên thực hiện: Nhóm 18\n• Nguyễn Hoàng Thành Tỷ — MSSV: 2001230872 (Trưởng nhóm)\n• Lê Minh Hoài — MSSV: 2001230256"
p.font.name = "Arial"
p.font.size = Pt(12)
p.font.color.rgb = RGBColor(226, 232, 240)
p.space_before = Pt(16)

add_speaker_notes(s1, "Kính chào Thầy Cô và các bạn. Hôm nay Nhóm 18 xin được báo cáo đồ án kết thúc môn Nhập môn Dữ liệu lớn với đề tài: 'Phân tích dữ liệu tin đăng và xây dựng hệ thống ước tính giá rao bán nhà ở tại TP.HCM bằng Apache Spark'. Đồ án do ThS. Phan Thị Ngọc Mai hướng dẫn, thực hiện bởi hai thành viên Nguyễn Hoàng Thành Tỷ và Lê Minh Hoài. Bài trình bày hôm nay sẽ ưu tiên giải thích bản chất dòng dữ liệu đi qua pipeline Big Data, cơ chế phân tán của Spark, quy trình làm sạch thực nghiệm và mô hình hồi quy học máy phục vụ thời gian thực.")

# ==============================================================================
# SLIDE 2: BÀI TOÁN DƯỚI GÓC NHÌN HỌC MÁY
# ==============================================================================
s2 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s2, "Bối Cảnh & Đặt Vấn Đề", "Bài Toán Dưới Góc Nhìn Học Máy", "Mô hình hóa bài toán định giá tự động dưới dạng học có giám sát trên dữ liệu quy mô lớn", 2)

cards_s2 = [
    ("Bản Chất Học Có Giám Sát", "Đây là bài toán hồi quy (Regression) có giám sát. Biến mục tiêu y là mức giá rao bán số học (tỷ VND), được dự đoán từ vector đặc trưng x bao gồm diện tích, tọa độ không gian và công năng nhà ở.", BLUE_ACCENT),
    ("Quá Tải Lựa Chọn (Information Overload)", "Hàng triệu tin rao bán bất động sản khiến người mua bị lạc trong ma trận thông tin, rất khó tự ước lượng xem mức giá người bán đưa ra có hợp lý so với mặt bằng chung hay không.", ORANGE_ACCENT),
    ("Tạo Giá Trị Định Lượng Thực Tế", "Cung cấp một khoảng giá tham chiếu khoa học (Automated Valuation Model - AVM), giúp người mua tự tin đàm phán, tránh bẫy giá ảo và minh bạch hóa giao dịch.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s2):
    x = Inches(0.8 + i * 4.0)
    add_card(s2, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s2.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"0{i+1}"
    p.font.size = Pt(28)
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

add_speaker_notes(s2, "Dưới góc nhìn Machine Learning: Bài toán định giá nhà ở là một bài toán hồi quy có giám sát. Mục tiêu là tìm hàm ánh xạ từ vector đặc trưng x (gồm diện tích, quận, phường, số phòng) sang giá trị số học liên tục y là giá nhà tính bằng tỷ đồng. Người mua nhà hiện nay đối mặt với sự quá tải thông tin trầm trọng; một mô hình định giá tự động AVM khách quan sẽ giải quyết trực diện bài toán này.")

# ==============================================================================
# SLIDE 3: ĐỘNG LỰC & GIÁ TRỊ GIẢI PHÁP
# ==============================================================================
s3 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s3, "Bối Cảnh & Đặt Vấn Đề", "Động Lực Nghiên Cứu & Giá Trị Đề Tài", "Xây dựng cầu nối vững chắc giữa công nghệ xử lý dữ liệu lớn và nhu cầu tài chính an cư của người dân", 3)

cards_s3 = [
    ("Động Lực Thực Tiễn Thị Trường", "TP.HCM là đô thị đặc biệt với hơn 10 triệu dân. Giá nhà tăng nhanh và phân hóa sâu sắc giữa 22 quận huyện, đòi hỏi phương pháp xử lý dữ liệu lớn để nắm bắt biến động.", BLUE_ACCENT),
    ("Rào Cản Về Công Cụ Truyền Thống", "Các phương pháp định giá thủ công (so sánh 3-5 căn lân cận) mang tính chủ quan cao, tốn thời gian và không thể xử lý nổi hàng triệu tin đăng sinh ra liên tục mỗi ngày.", ORANGE_ACCENT),
    ("Tích Hợp Bài Toán Tài Chính An Cư", "Không dừng lại ở việc dự báo giá tĩnh, hệ thống kết nối giá trị nhà với bài toán tài chính cá nhân: tính toán lộ trình tích lũy vốn tự có và kế hoạch trả nợ vay ngân hàng an toàn.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s3):
    x = Inches(0.8 + i * 4.0)
    add_card(s3, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s3.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"0{i+1}"
    p.font.size = Pt(28)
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

add_speaker_notes(s3, "Động lực nghiên cứu của nhóm xuất phát từ chính nhu cầu thực tế: Người mua nhà không chỉ cần biết căn nhà đó giá bao nhiêu, mà quan trọng hơn là: 'Với mức thu nhập và tiền tiết kiệm hiện tại, liệu tôi có đủ khả năng mua căn nhà này không, và trả nợ ngân hàng như thế nào để không bị vỡ nợ?'. Đề tài giải quyết trọn vẹn cả hai vế: định giá dữ liệu lớn và tư vấn kế hoạch tài chính.")

# ==============================================================================
# SLIDE 4: BỘ DỮ LIỆU & NGUỒN DỮ LIỆU GỐC
# ==============================================================================
s4 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s4, "Bộ Dữ Liệu & Nguồn Gốc", "Nguồn Dữ Liệu Gốc oceanNG & Cấu Trúc File", "Tập dữ liệu tin đăng bất động sản quy mô lớn tại Việt Nam được tổ chức dưới dạng các phân mảnh Parquet", 4)

cards_s4 = [
    ("Nguồn Dữ Liệu oceanNG", "Tập dữ liệu nguồn mở quy mô lớn chuyên sâu về bất động sản Việt Nam.\n• Tổng số dòng: 3.535.474 bản ghi\n• Định dạng gốc: Apache Parquet (10 partition files)\n• Cơ chế nén: Snappy tối ưu hóa đọc/ghi.", BLUE_ACCENT),
    ("Nhóm Thuộc Tính Cốt Lõi", "Gồm 19 trường dữ liệu phản ánh toàn diện tin rao:\n• Biến mục tiêu: `price_billion` (tỷ đồng)\n• Thuộc tính vật lý: `area_m2`, `bedroom`, `bathroom`, `floors`\n• Tọa độ hành chính: `district`, `ward`, `street`\n• Phân loại: `property_type`, `title`, `description`.", ORANGE_ACCENT),
    ("Thuộc Tính Thời Gian", "Trường `publish_date` lưu mốc thời gian xuất bản tin đăng.\n• Cho phép theo dõi vòng đời tin rao\n• Là cơ sở toán học để phân chia tập huấn luyện và kiểm thử theo chuỗi thời gian (Temporal Split) khách quan.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s4):
    x = Inches(0.8 + i * 4.0)
    add_card(s4, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s4.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Mục 0{i+1}"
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
    p.font.size = Pt(11)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(8)

add_speaker_notes(s4, "Đi vào bộ dữ liệu: Nhóm sử dụng nguồn oceanNG với hơn 3,53 triệu bản ghi thô, lưu trữ trong 10 tệp Parquet. Bộ dữ liệu gồm 19 trường thuộc tính, bao gồm biến mục tiêu giá, diện tích, các đặc trưng cấu trúc nhà và tọa độ hành chính. Đặc biệt, thuộc tính publish_date cho phép nhóm theo dõi tiến trình thời gian của tin rao để phục vụ việc chia tập dữ liệu chuẩn mực.")

# ==============================================================================
# SLIDE 5: ĐẶC TÍNH BỘ DỮ LIỆU (4V BIG DATA)
# ==============================================================================
s5 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s5, "Bộ Dữ Liệu & Nguồn Gốc", "Đặc Điểm Bộ Dữ Liệu: Phân Tích 4V", "Tập dữ liệu hội tụ đầy đủ 4 tính chất kinh điển của bài toán Dữ liệu lớn (Big Data)", 5)

v4_boxes = [
    ("Volume (Khối Lượng Lớn)", "3.535.474 dòng tin đăng thô. Kích thước vượt xa giới hạn bộ nhớ của các thư viện truyền thống như Pandas, đòi hỏi cơ chế nạp phân mảnh và xử lý phân tán.", BLUE_ACCENT),
    ("Velocity (Tốc Độ Sinh Dữ Liệu)", "Tin đăng được người dùng và môi giới sản sinh liên tục 24/7. Hàng nghìn tin được tạo mới, cập nhật giá hoặc làm mới (up-top) theo từng giờ.", ORANGE_ACCENT),
    ("Variety (Tính Đa Dạng)", "Pha trộn giữa loại hình Bán, Cho thuê, Sang nhượng, Đất nền; kết hợp giữa dữ liệu số có cấu trúc (diện tích, giá) và văn bản tự do phi cấu trúc (mô tả).", GREEN_ACCENT),
    ("Veracity (Độ Tin Cậy & Nhiễu)", "Tỷ lệ tin rác, tin đăng lại và giá ảo chiếm hơn 90%. Đây là thách thức kỹ thuật lớn nhất buộc phải thiết kế quy trình PySpark ETL 6 tầng lọc nghiêm ngặt.", NAVY)
]
for i, (title, desc, color) in enumerate(v4_boxes):
    x = Inches(0.8 + (i % 2) * 6.0)
    y = Inches(2.0 + (i // 2) * 2.4)
    add_card(s5, x, y, Inches(5.73), Inches(2.2))
    tb = s5.shapes.add_textbox(x + Inches(0.3), y + Inches(0.2), Inches(5.13), Inches(1.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(11.5)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(6)

add_speaker_notes(s5, "Phân tích 4V Big Data: Volume với hơn 3,5 triệu dòng dữ liệu; Velocity với tần suất tin đăng 24/7; Variety kết hợp số học và text mô tả tự do; và quan trọng nhất là Veracity - độ tin cậy thấp do môi giới đăng tin ảo rất nhiều. Để giải quyết triệt để 4V này, Apache Spark là nền tảng điện toán phân tán duy nhất phù hợp.")

# ==============================================================================
# SLIDE 6: PHÂN BỐ DỮ LIỆU THỊ TRƯỜNG TP.HCM
# ==============================================================================
s6 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s6, "Khảo Sát Phân Bố", "Đặc Trưng Phân Bố Dữ Liệu Thị Trường", "Phân tích quy luật phân bố lệch phải (Right-Skewed) của giá trị bất động sản", 6)

cards_s6 = [
    ("Độ Lệch Phải Điển Hình (Skewness)", "Hơn 80% tin đăng tập trung ở dải giá bình dân và trung cấp (từ 2 đến 7 tỷ VND). Một số lượng nhỏ bất động sản cao cấp, biệt thự trung tâm kéo dài đuôi phân phối lên đến 50 - 100 tỷ VND.", BLUE_ACCENT),
    ("Mức Độ Tập Trung Nguồn Cung", "Các đô thị mới như TP. Thủ Đức, Quận 7, Quận Bình Thạnh chiếm hơn 50% tổng số tin rao bán toàn thành phố. Các huyện ngoại thành (Cần Giờ, Củ Chi) có mật độ tin thấp hơn nhưng diện tích lớn hơn.", ORANGE_ACCENT),
    ("Sự Phân Cực Đơn Giá Không Gian", "Đơn giá sàn có biên độ dao động cực lớn: từ 25 - 35 triệu/m² ở khu vực ven đô (Bình Chánh, Hóc Môn) lên tới 140 - 250 triệu/m² tại lõi trung tâm lịch sử (Quận 1, Quận 3).", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s6):
    x = Inches(0.8 + i * 4.0)
    add_card(s6, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s6.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Đặc Trưng 0{i+1}"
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

add_speaker_notes(s6, "Khảo sát phân bố dữ liệu: Dữ liệu giá bất động sản có tính chất lệch phải (Right-skewed) rất mạnh. Đa số tập trung ở mức 2 đến 7 tỷ, nhưng có đuôi dài lên đến hàng chục tỷ. Nguồn cung tập trung lớn nhất tại TP. Thủ Đức và Quận 7, trong khi đơn giá có sự phân cực dữ dội giữa trung tâm Quận 1 và các huyện ven đô.")

# ==============================================================================
# SLIDE 7: Ý NGHĨA PHÂN BỐ VỚI MÔ HÌNH HỌC MÁY
# ==============================================================================
s7 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s7, "Khảo Sát Phân Bố", "Ý Nghĩa Của Phân Bố Đối Với Huấn Luyện Mô Hình", "Những bài học rút ra từ đặc trưng phân bố để định hướng thiết kế Pipeline thuật toán", 7)

cards_s7 = [
    ("Nguy Cơ Thao Túng Sai Số Bởi Outliers", "Nếu huấn luyện mô hình OLS thông thường mà không có điều chuẩn, các căn biệt thự 80 - 100 tỷ sẽ kéo lệch hoàn toàn đường hồi quy, làm sai lệch kết quả dự đoán của 90% căn nhà phổ thông.", ORANGE_ACCENT),
    ("Giải Pháp Điều Chuẩn L2 (Ridge Penalty)", "Bắt buộc phải áp dụng điều chuẩn Ridge L2: thêm thành phần phạt λ||w||₂² vào hàm mất mát để kiểm soát độ lớn của các trọng số w, giữ mô hình ổn định trước các mẫu cá biệt.", BLUE_ACCENT),
    ("Chuẩn Hóa Z-Score & Trọng Số Trung Vị", "Áp dụng StandardScaler để đưa các đặc trưng về cùng thang đo (mean = 0, std = 1), đồng thời sử dụng chỉ số Trung vị (Median) thay cho Trung bình (Mean) khi thiết lập các mốc tham chiếu.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s7):
    x = Inches(0.8 + i * 4.0)
    add_card(s7, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s7.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Ý Nghĩa 0{i+1}"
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

add_speaker_notes(s7, "Từ đặc trưng phân bố này, nhóm rút ra nguyên lý thiết kế mô hình: Không thể dùng hồi quy tuyến tính cổ điển không điều chuẩn, vì chỉ cần vài căn nhà trăm tỷ là đường hồi quy bị bẻ cong ngay. Bắt buộc phải có điều chuẩn L2 để khống chế trọng số, kết hợp với chuẩn hóa Z-score và dùng Median làm thước đo baseline.")

# ==============================================================================
# SLIDE 8: THÁCH THỨC 1: GIÁ ẢO TRẢ TRƯỚC (BAIT PRICING)
# ==============================================================================
s8 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s8, "Thách Thức Chất Lượng Dữ Liệu", "Thách Thức 1: Vấn Nạn Giá Ảo Trả Trước (Bait Pricing)", "Bẫy dữ liệu tinh vi của môi giới bất động sản và cơ chế bóc tách bằng kiểm tra chéo", 8)

cards_s8 = [
    ("Hiện Tượng Mồi Nhử (Bait Pricing)", "Môi giới cố tình đăng tiêu đề căn nhà phố Quận 7 nhưng ghi giá chỉ '500 triệu' hoặc '1,2 tỷ'. Khi đọc kỹ mô tả, đây thực chất chỉ là số tiền đặt cọc đợt 1 hoặc vốn tự có ban đầu để vay ngân hàng.", ORANGE_ACCENT),
    ("Hậu Quả Nếu Đưa Vào Huấn Luyện", "Mô hình sẽ học nhầm rằng 'nhà Quận 7 chỉ có giá 500 triệu', dẫn đến suy luận sai lệch hoàn toàn trên toàn bộ phân khúc nhà phố.", SLATE),
    ("Giải Pháp Kiểm Tra Chéo Đơn Giá Sàn", "Xây dựng biểu thức logic kiểm tra chéo: `price_billion * 1000 / area_m2` bắt buộc phải nằm trong khoảng [8, 800] triệu/m². Bất kỳ căn nhà nào có đơn giá dưới 8 triệu/m² lập tức bị gắn cờ và loại trừ.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s8):
    x = Inches(0.8 + i * 4.0)
    add_card(s8, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s8.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Vấn Đề 0{i+1}"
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

add_speaker_notes(s8, "Thách thức thứ nhất là vấn nạn giá ảo trả trước. Rất nhiều tin rao nhà 5 tỷ nhưng môi giới chỉ để giá 500 triệu nhằm câu view. Nếu đưa vào học máy, AI sẽ học sai bản chất thị trường. Nhóm đã giải quyết bằng bộ lọc kiểm tra chéo đơn giá sàn: lấy giá chia cho diện tích, nếu nhỏ hơn 8 triệu/m2 là loại bỏ ngay.")

# ==============================================================================
# SLIDE 9: THÁCH THỨC 2: TIN ĐĂNG TRÙNG LẶP HÀNG LOẠT
# ==============================================================================
s9 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s9, "Thách Thức Chất Lượng Dữ Liệu", "Thách Thức 2: Tin Đăng Trùng Lặp Hàng Loạt (Duplicates)", "Hiện tượng môi giới sao chép tin đăng làm sai lệch tần suất phân bố thống kê", 9)

cards_s9 = [
    ("Bản Chất Trùng Lặp (Cross-Posting)", "Một bất động sản duy nhất được 20-30 môi giới khác nhau copy bài đăng, chỉnh sửa số điện thoại và đăng lại liên tục lên nhiều chuyên mục khác nhau trong cùng một tháng.", ORANGE_ACCENT),
    ("Hậu Quả Thống Kê & Học Máy", "Gây hiện tượng thiên lệch tần suất (Frequency Bias). Những căn nhà bị đăng lại nhiều lần sẽ chiếm trọng số áp đảo, biến tập dữ liệu huấn luyện thành bản sao cục bộ.", SLATE),
    ("Thuật Toán Mã Băm Toàn Văn SHA-256", "Chuẩn hóa chuỗi thông tin định danh thành canonical text và băm một chiều SHA-256 tạo ra khóa `Signature`. Sử dụng hàm cửa sổ Spark giữ duy nhất 1 tin đại diện/tháng.", BLUE_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s9):
    x = Inches(0.8 + i * 4.0)
    add_card(s9, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s9.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Vấn Đề 0{i+1}"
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

add_speaker_notes(s9, "Thách thức thứ hai là tin đăng trùng lặp hàng loạt. Một căn nhà được hàng chục môi giới copy đăng lại nhiều lần trong tháng. Nhóm thiết kế thuật toán mã băm SHA-256 để tạo chữ ký duy nhất cho căn nhà, sau đó dùng window partition trong Spark chỉ giữ lại 1 bản ghi duy nhất trong tháng, loại bỏ hoàn toàn nhiễu trùng lặp.")

# ==============================================================================
# SLIDE 10: THÁCH THỨC 3: GIÁ RAO BÁN VS GIÁ GIAO DỊCH THẬT
# ==============================================================================
s10 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s10, "Thách Thức Chất Lượng Dữ Liệu", "Thách Thức 3: Nghịch Lý Giá Rao Bán vs Giá Chốt Thật", "Nhận thức ranh giới của dữ liệu và giải pháp thiết lập Dải tham khảo hiệu chỉnh sai số", 10)

cards_s10 = [
    ("Khoảng Trống Tâm Lý (Asking vs Sold)", "Giá rao bán (Asking Price) là kỳ vọng một chiều của người bán, thường bị cộng thêm 5 - 15% biên độ thương lượng để 'bớt lộc' khi giao dịch công chứng.", ORANGE_ACCENT),
    ("Ranh Giới Thực Nghiệm", "Dữ liệu giao dịch thật được bảo mật tại các văn phòng công chứng và cơ quan thuế, không công khai. Do đó, mô hình học máy học trên giá rao chào bán.", SLATE),
    ("Dải Tham Khảo Hiệu Chuẩn (Calibration Range)", "Thay vì trả về một con số đơn lẻ gây ngộ nhận, hệ thống sinh ra một dải giá tin cậy nhân tử số mũ: `[ŷ * exp(-q), ŷ * exp(q)]`, phản ánh đúng biên độ thương lượng thực tế.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s10):
    x = Inches(0.8 + i * 4.0)
    add_card(s10, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s10.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Vấn Đề 0{i+1}"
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

add_speaker_notes(s10, "Thách thức thứ ba là giá rao luôn chênh lệch với giá chốt thật từ 5 đến 15% do tâm lý thương lượng. Vì không có dữ liệu công chứng bí mật, nhóm đã đề xuất giải pháp dải tham chiếu hiệu chỉnh Calibration Range. Khi người dùng nhập nhà, mô hình trả về một khoảng giá khả thi chứ không đưa ra 1 con số tuyệt đối, giúp người mua có căn cứ thương lượng thực tế.")

# ==============================================================================
# SLIDE 11: Ý TƯỞNG CỐT LÕI: BIỂU DIỄN VECTOR ĐẶC TRƯNG
# ==============================================================================
s11 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s11, "Nguyên Lý Thuật Toán", "Ý Tưởng Cốt Lõi: Biểu Diễn Vector Đặc Trưng", "Chuyển hóa thông tin nhà ở phi cấu trúc thành vector toán học nhiều chiều trong không gian đặc trưng", 11)

cards_s11 = [
    ("Vector Thuộc Tính Nhà Ở x", "Mỗi bất động sản được ánh xạ thành một vector đa chiều:\n`x = [Diện tích, Số phòng, Mã hóa Quận, Mã hóa Phường, Cờ thiếu]`\nĐảm bảo phản ánh toàn diện cả yếu tố vật lý và vị trí địa lý.", BLUE_ACCENT),
    ("Vector Trọng Số Học Máy w", "Mô hình hồi quy học một vector trọng số w tương ứng:\n• Trọng số dương lớn cho diện tích và các quận trung tâm\n• Trọng số âm hoặc nhỏ cho các khu vực vùng ven xa trung tâm\n• Phản ánh giá trị gia tăng của từng mét vuông sàn.", GREEN_ACCENT),
    ("Tích Vô Hướng Ước Tính Giá ŷ", "Mức giá dự đoán được tính toán tức thời bằng tích vô hướng:\n`ŷ = wᵀx + b`\nPhép tính ma trận có độ phức tạp O(d), cho phép suy luận hàng triệu bản ghi trong tích tắc.", NAVY)
]
for i, (title, desc, color) in enumerate(cards_s11):
    x = Inches(0.8 + i * 4.0)
    add_card(s11, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s11.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Nguyên Lý 0{i+1}"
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

add_speaker_notes(s11, "Về mặt toán học: Ý tưởng cốt lõi là mã hóa mỗi căn nhà thành một vector đặc trưng x trong không gian nhiều chiều. Mô hình học máy sẽ tối ưu vector trọng số w. Khi có một căn nhà mới, giá dự đoán y_mũ đơn giản là tích vô hướng giữa w và x cộng với hệ số chệch b. Phép tính này cực kỳ nhẹ, giúp hệ thống suy luận thời gian thực mà không bị nghẽn CPU.")

# ==============================================================================
# SLIDE 12: KỸ THUẬT XỬ LÝ & TRÍCH XUẤT ĐẶC TRƯNG
# ==============================================================================
s12 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s12, "Nguyên Lý Thuật Toán", "Kỹ Thuật Xử Lý & Trích Xuất Đặc Trưng (Feature Engineering)", "Chuẩn bị dữ liệu đầu vào sạch, đầy đủ và bảo toàn thông tin cho thuật toán phân tán", 12)

cards_s12 = [
    ("Missing Indicator & Median Imputer", "Đối với các cột bị khuyết (như số phòng ngủ, phòng tắm), hệ thống tạo một cờ nhị phân `_is_missing` để giữ lại tín hiệu khuyết, sau đó điền giá trị thiếu bằng trung vị phân khúc.", BLUE_ACCENT),
    ("StringIndexer & OneHotEncoder", "Các biến danh mục không gian (`district`, `ward`) được mã hóa thành các chỉ số số nguyên, sau đó chuyển thành vector nhị phân thưa (Sparse One-Hot Vector) tiết kiệm RAM.", ORANGE_ACCENT),
    ("VectorAssembler & StandardScaler", "Gộp toàn bộ các vector thành phần thành một cột `features` duy nhất, sau đó chuẩn hóa Z-score để các đặc trưng có phương sai đơn vị, giúp thuật toán Gradient Descent hội tụ nhanh.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s12):
    x = Inches(0.8 + i * 4.0)
    add_card(s12, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s12.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Kỹ Thuật 0{i+1}"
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

add_speaker_notes(s12, "Slide 12 mô tả các kỹ thuật Feature Engineering: Thay vì xóa các dòng thiếu số phòng ngủ, nhóm tạo cờ Missing Indicator để giữ lại thông tin; mã hóa One-Hot cho quận huyện thành vector thưa; sau đó dùng VectorAssembler và StandardScaler để đưa tất cả về cùng độ lệch chuẩn đơn vị.")

# ==============================================================================
# SLIDE 13: KIẾN TRÚC TỔNG THỂ HAI PHA (HÌNH 3.1)
# ==============================================================================
s13 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s13, "Kiến Trúc Hệ Thống", "Kiến Trúc Hai Pha: Offline Training vs Online Serving", "Phân tách rõ ràng giữa hạ tầng xử lý dữ liệu lớn ngoại tuyến và dịch vụ suy luận trực tuyến", 13)

fig_path = ROOT / "artifacts/figures/s01_system_architecture.png"
if fig_path.exists():
    s13.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s13, "Slide 13 trình bày Sơ đồ kiến trúc tổng thể hai pha (Hình 3.1): Pha 1 là Offline Processing chạy bằng Apache Spark, đảm nhiệm toàn bộ việc đọc Parquet thô 3,5 triệu dòng, chạy ETL 6 tầng lọc và huấn luyện mô hình MLlib rồi lưu các artifact trọng số xuống đĩa. Pha 2 là Online Serving, FastAPI backend sẽ load các trọng số này lên RAM để phục vụ suy luận trực tuyến cho giao diện người dùng với độ trễ chỉ 0,45 giây.")

# ==============================================================================
# SLIDE 14: CƠ CHẾ PHÂN TÁN SPARK: DRIVER & EXECUTORS
# ==============================================================================
s14 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s14, "Hạ Tầng Tính Toán Phân Tán", "Cơ Chế Phân Tán Spark: Driver & Executors", "Cách thức Apache Spark điều phối job, phân rã đồ thị DAG và thực thi song song các Tasks", 14)

cards_s14 = [
    ("Spark Driver (Bộ Điều Khiển)", "Tiếp nhận chương trình PySpark, phân tích cú pháp SQL/DataFrame, xây dựng đồ thị có hướng không chu trình (DAG), tối ưu hóa kế hoạch logic qua Catalyst và điều phối tài nguyên.", BLUE_ACCENT),
    ("Cluster Manager & Stages", "Chia DAG thành các Stages độc lập dựa trên ranh giới xáo trộn dữ liệu (Shuffle Boundaries). Chuyển đổi các biến đổi (Transformations) thành các gói công việc cụ thể.", ORANGE_ACCENT),
    ("Executors & Tasks Song Song", "Các tiến trình thực thi (Executors) chạy trên từng lõi CPU, tiếp nhận các Tasks độc lập để tính toán đồng thời trên từng phân vùng dữ liệu (Partitions) được nạp trên RAM.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s14):
    x = Inches(0.8 + i * 4.0)
    add_card(s14, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s14.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Thành Phần 0{i+1}"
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

add_speaker_notes(s14, "Slide 14 làm rõ cơ chế tính toán phân tán của Spark: Driver đóng vai trò tổng điều phối, nhận code và dịch thành đồ thị DAG, phân rã thành các Stages. Các Executor bên dưới sẽ nhận từng Task và chạy song song trên các phân vùng dữ liệu độc lập. Khi cần lọc hoặc biến đổi, Spark xử lý trực tiếp trên RAM, tránh nghẽn cổ chai ghi đĩa.")

# ==============================================================================
# SLIDE 15: TỐI ƯU HÓA LƯU TRỮ PARQUET & NÉN SNAPPY
# ==============================================================================
s15 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s15, "Hạ Tầng Tính Toán Phân Tán", "Tối Ưu Hóa Lưu Trữ: Apache Parquet & Nén Snappy", "Tiết kiệm 75% dung lượng lưu trữ và tăng tốc độ đọc dữ liệu gấp 5–10 lần so với định dạng CSV", 15)

cards_s15 = [
    ("Định Dạng Dạng Cột (Columnar)", "Khác với CSV lưu theo dòng, Parquet tổ chức dữ liệu theo cột. Khi câu truy vấn hồi quy chỉ cần cột `price_billion` và `area_m2`, Spark chỉ cần đọc 2 cột này từ đĩa, bỏ qua 17 cột còn lại.", BLUE_ACCENT),
    ("Nén Snappy Cân Bằng Cao", "Thuật toán nén Snappy của Google được thiết kế đặc biệt cho Big Data: tốc độ nén và giải nén cực nhanh, tốn rất ít chu kỳ CPU, tối ưu hóa băng thông I/O.", ORANGE_ACCENT),
    ("Predicate Pushdown & Footer", "Footer lưu trữ thống kê Min/Max của từng Row Group, giúp Spark nhảy cóc qua hàng triệu dòng không thỏa mãn điều kiện lọc mà không cần tốn công giải nén dữ liệu.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s15):
    x = Inches(0.8 + i * 4.0)
    add_card(s15, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s15.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Ưu Điểm 0{i+1}"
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

add_speaker_notes(s15, "Tại sao dùng Parquet thay vì CSV? Parquet lưu trữ dạng cột, giúp giảm 75% dung lượng đĩa nhờ nén Snappy. Quan trọng hơn, khi đọc dữ liệu để huấn luyện, Spark chỉ cần nạp đúng các cột đặc trưng cần thiết lên RAM nhờ kỹ thuật Column Projection và Predicate Pushdown, giúp tốc độ đọc nhanh gấp 5 đến 10 lần.")

# ==============================================================================
# SLIDE 16: GIẢI PHÁP ADAPTER JAVA TRÊN WINDOWS
# ==============================================================================
s16 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s16, "Hạ Tầng Tính Toán Phân Tán", "Giải Pháp Tùy Biến: Bộ Adapter Java Cho Windows", "Khắc phục triệt để lỗi quyền hạn POSIX và rào cản tương thích winutils của hệ sinh thái Hadoop", 16)

cards_s16 = [
    ("Rào Cản Môi Trường Windows", "Hadoop và Spark gốc được thiết kế cho Linux, yêu cầu thư viện `winutils.exe` và các hàm gọi API quyền hạn POSIX mà Windows NTFS không hỗ trợ đầy đủ, thường xuyên gây crash ứng dụng.", ORANGE_ACCENT),
    ("Mã Nguồn ProjectLocalFileSystem.java", "Nhóm đã tự lập trình và biên dịch lớp Java kế thừa `RawLocalFileSystem`, ghi đè các hàm kiểm tra quyền hạn tệp tin (File Permissions) để tương thích 100% với môi trường Windows Local.", BLUE_ACCENT),
    ("Khả Năng Chạy Độc Lập Hoàn Toàn", "Giúp toàn bộ hệ thống PySpark có thể khởi động ngay trên máy tính cá nhân hoặc máy chủ Windows thông thường mà không cần cài đặt cụm Hadoop cồng kềnh hay máy ảo Linux.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s16):
    x = Inches(0.8 + i * 4.0)
    add_card(s16, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s16.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Điểm Sáng 0{i+1}"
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

add_speaker_notes(s16, "Một điểm nhấn kỹ thuật quan trọng của nhóm ở slide 16: Khi chạy Spark trên Windows, sinh viên thường bị vướng lỗi winutils và quyền hạn POSIX. Nhóm đã tự tay lập trình lớp Java 'ProjectLocalFileSystem.java' để ghi đè cơ chế kiểm tra quyền hạn, giúp Spark chạy cục bộ trên Windows ổn định 100% mà không phụ thuộc vào công cụ thứ ba.")

# ==============================================================================
# SLIDE 17: QUY TRÌNH PYSPARK ETL 6 TẦNG LỌC (HÌNH 3.2)
# ==============================================================================
s17 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s17, "Quy Trình PySpark ETL", "Quy Trình PySpark ETL 6 Tầng Lọc Dữ Liệu", "Quy trình sàng lọc nghiêm ngặt từ 3.535.474 tin thô xuống còn 133.779 tin đạt chuẩn nghiên cứu", 17)

fig_path = ROOT / "artifacts/figures/s02_data_funnel_flow.png"
if fig_path.exists():
    s17.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s17, "Slide 17 mô tả sơ đồ luồng dữ liệu PySpark ETL 6 tầng lọc (Hình 3.2): Từ 3,53 triệu bản ghi thô ban đầu, dữ liệu lần lượt đi qua Tầng 1 lọc Schema, Tầng 2 lọc giao dịch Bán, Tầng 3 lọc thuộc tính địa lý và diện tích, Tầng 4 kiểm tra chéo ngữ nghĩa đơn giá, Tầng 5 khử tin đăng lại bằng SHA-256, và Tầng 6 là tạo tập Cohort core_v1 với 133.779 tin đạt chuẩn.")

# ==============================================================================
# SLIDE 18: TẦNG 1 & 2: PHÂN LOẠI REGEX (HÌNH 3.3)
# ==============================================================================
s18 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s18, "Quy Trình PySpark ETL", "Tầng 1 & 2: Bộ Quy Tắc Phân Loại Regex (rules.py)", "Cây quyết định ngữ nghĩa nhận diện chính xác tin Bán và loại trừ tin Cho thuê, Sang nhượng", 18)

fig_path = ROOT / "artifacts/figures/s03_rule_decision_tree.png"
if fig_path.exists():
    s18.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s18, "Ở Tầng 1 và 2 (Hình 3.3): Nhóm xây dựng cây quyết định Regex trong module rules.py. Thách thức là nhiều tin cho thuê bị môi giới gán nhãn sai thành bán. Thuật toán sẽ quét cả tiêu đề và mô tả: nếu chứa các từ khóa thuê, cọc, sang nhượng thì loại bỏ ngay; chỉ giữ lại những tin có từ khóa Bán chuẩn xác và xác định đúng loại hình Nhà riêng hoặc Căn hộ.")

# ==============================================================================
# SLIDE 19: TẦNG 3 & 4: LỌC NGƯỠNG VẬT LÝ & KIỂM TRA CHÉO
# ==============================================================================
s19 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s19, "Quy Trình PySpark ETL", "Tầng 3 & 4: Lọc Ngưỡng Vật Lý & Kiểm Tra Ngữ Nghĩa", "Thiết lập các ranh giới thực tế để loại trừ dữ liệu gõ nhầm và bẫy giá ảo trả trước", 19)

table_filters = [
    ("Quy tắc lọc dữ liệu", "Biểu thức điều kiện kiểm tra", "Mục đích loại trừ"),
    ("Ngưỡng diện tích sàn", "10 m² ≤ area_m2 ≤ 1.000 m²", "Loại bỏ diện tích ảo, nhà siêu nhỏ hoặc nhầm đất dự án"),
    ("Ngưỡng giá trị tài sản", "0.3 tỷ ≤ price_billion ≤ 100 tỷ VND", "Loại bỏ tin đăng nhầm vài triệu hoặc giá phi lý hàng nghìn tỷ"),
    ("Kiểm tra chéo đơn giá sàn", "8 tr/m² ≤ (Price * 1000 / Area) ≤ 800 tr/m²", "Bắt buộc đơn giá nằm trong biên độ bất động sản TP.HCM"),
    ("Loại trừ giá ảo trả trước", "Văn bản chứa 'chỉ cần trả trước', 'thanh toán đợt 1'", "Loại trừ bẫy giá đặt cọc của môi giới"),
    ("Chuẩn hóa địa bàn 22 quận", "District thuộc danh mục 22 đơn vị hành chính", "Loại trừ tin đăng tỉnh lân cận nhưng gắn mác TP.HCM")
]
tbl_shape = s19.shapes.add_table(len(table_filters), 3, Inches(0.8), Inches(2.0), Inches(11.73), Inches(4.5))
tbl = tbl_shape.table
tbl.columns[0].width = Inches(3.2)
tbl.columns[1].width = Inches(4.5)
tbl.columns[2].width = Inches(4.03)
for r_idx, row in enumerate(table_filters):
    for c_idx, val in enumerate(row):
        cell = tbl.cell(r_idx, c_idx)
        cell.text = val
        p = cell.text_frame.paragraphs[0]
        p.font.name = "Arial"
        if r_idx == 0:
            p.font.bold = True
            p.font.size = Pt(11)
            p.font.color.rgb = WHITE
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY
        else:
            p.font.size = Pt(10)
            p.font.color.rgb = SLATE
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else LIGHT_GRAY

add_speaker_notes(s19, "Slide 19 chi tiết hóa các ngưỡng vật lý ở Tầng 3 và 4: Diện tích từ 10 đến 1.000m2, giá từ 300 triệu đến 100 tỷ, và đơn giá sàn từ 8 đến 800 triệu/m2. Bất kỳ tin nào ghi giá 500 triệu cho căn 100m2 ở Quận 1 sẽ bị phát hiện là giá ảo trả trước và lập tức bị loại bỏ khỏi tập dữ liệu.")

# ==============================================================================
# SLIDE 20: TẦNG 5: KHỬ TIN TRÙNG BẰNG SHA-256
# ==============================================================================
s20 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s20, "Quy Trình PySpark ETL", "Tầng 5: Thuật Toán Khử Tin Trùng Lặp Bằng SHA-256", "Phát hiện và khử trùng lặp toàn văn chuẩn hóa giúp giữ lại tin đăng duy nhất cho mỗi căn nhà", 20)

cards_s20 = [
    ("Bước 1: Chuẩn Hóa Chuỗi Định Danh", "Trích xuất và ghép các trường cốt lõi thành chuỗi canonical text:\n`{district}_{ward}_{property_type}_{area_rounded}_{price_rounded}`\nChuyển về chữ thường, loại bỏ toàn bộ khoảng trắng thừa.", BLUE_ACCENT),
    ("Bước 2: Băm Mã Hóa SHA-256", "Áp dụng hàm băm một chiều SHA-256 trên chuỗi chuẩn hóa để sinh ra khóa đại diện `Signature` dài 64 ký tự hex duy nhất cho mỗi căn nhà.", ORANGE_ACCENT),
    ("Bước 3: Gom Nhóm Cửa Sổ Theo Tháng", "Sử dụng hàm cửa sổ `Window.partitionBy('Signature', 'year_month')`, lọc giữ bản ghi đầu tiên `row_number == 1`, loại bỏ toàn bộ các tin up-top trùng lặp trong cùng tháng.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s20):
    x = Inches(0.8 + i * 4.0)
    add_card(s20, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s20.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(11.5)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(10)

add_speaker_notes(s20, "Tại Tầng 5 ở slide 20: Nhóm xử lý tin trùng lặp bằng thuật toán băm SHA-256. Hệ thống ghép các trường địa chỉ, loại hình, diện tích và giá thành chuỗi canonical rồi băm mã hóa một chiều. Kết hợp hàm cửa sổ Spark theo tháng đăng, hệ thống chỉ giữ lại duy nhất 1 tin đại diện, loại bỏ hàng trăm nghìn tin đăng lại spam.")

# ==============================================================================
# SLIDE 21: TẦNG 6: TẬP COHORT CHUẨN CORE_V1
# ==============================================================================
s21 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s21, "Quy Trình PySpark ETL", "Tầng 6: Tập Cohort Nghiên Cứu Chuẩn (core_v1)", "133.779 tin đăng sạch chất lượng cao đại diện cho bức tranh toàn cảnh bất động sản TP.HCM", 21)

cards_s21 = [
    ("Tổng Dữ Liệu Sau Sàng Lọc", "• Dữ liệu thô ban đầu: 3.535.474 tin\n• Sau lọc Schema & Bán: 1.122.870 tin\n• Sau lọc Vật lý & Đơn giá: 452.190 tin\n• Sau khử trùng SHA-256: 133.779 tin\n• Tỷ lệ giữ lại: 3,82% mẫu tinh khiết.", BLUE_ACCENT),
    ("Cơ Cấu Hai Phân Khúc Nhà Ở", "• Nhà riêng (House): 19.467 tin (14,55%)\n• Căn hộ chung cư (Apartment): 114.312 tin (85,45%)\nPhản ánh đúng xu hướng giao dịch nhà ở hiện đại tại các đô thị lớn.", ORANGE_ACCENT),
    ("Độ Tin Cậy Để Huấn Luyện ML", "Tập dữ liệu đạt tỷ lệ kiểm chứng mẫu 98,0%, hoàn toàn sạch rác và sẵn sàng cung cấp tín hiệu học máy chất lượng cao cho Spark MLlib.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s21):
    x = Inches(0.8 + i * 4.0)
    add_card(s21, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s21.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Kết Quả 0{i+1}"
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

add_speaker_notes(s21, "Slide 21 tổng kết kết quả của Tầng 6: Tập Cohort core_v1 chốt lại ở con số 133.779 tin đăng đạt chuẩn (gồm 19.467 nhà riêng và 114.312 căn hộ), tương ứng tỷ lệ giữ lại là 3,82%. Đây là tập dữ liệu có chất lượng cao nhất, hoàn toàn sạch rác và không còn tin mồi nhử.")

# ==============================================================================
# SLIDE 22: PHÂN CHIA TẬP DỮ LIỆU TEMPORAL SPLIT (HÌNH 3.4)
# ==============================================================================
s22 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s22, "Huấn Luyện Học Máy", "Phân Chia Tập Dữ Liệu Theo Chuỗi Thời Gian", "Áp dụng Temporal Split để mô phỏng chính xác kịch bản dự đoán tương lai ngoài đời thực", 22)

fig_path = ROOT / "artifacts/figures/s04_temporal_split.png"
if fig_path.exists():
    s22.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s22, "Sang phần Machine Learning ở slide 22 (Hình 3.4): Nhóm không chia ngẫu nhiên mà dùng Temporal Split để tránh rò rỉ dữ liệu tương lai. Dữ liệu quá khứ làm tập Huấn luyện (Train) chiếm 58% với 78 nghìn tin; giai đoạn giữa làm tập Hiệu chỉnh (Validation) chiếm 13% với 17 nghìn tin; và giai đoạn sau cùng làm tập Kiểm thử độc lập (Test) chiếm 28% với 37 nghìn tin.")

# ==============================================================================
# SLIDE 23: THIẾT KẾ PIPELINE SPARK MLLIB (HÌNH 3.5)
# ==============================================================================
s23 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s23, "Huấn Luyện Học Máy", "Thiết Kế Pipeline Học Máy Phân Tán (Spark MLlib)", "Đóng gói toàn bộ chuỗi biến đổi đặc trưng và thuật toán hồi quy vào một Pipeline duy nhất", 23)

fig_path = ROOT / "artifacts/figures/s05_mllib_pipeline.png"
if fig_path.exists():
    s23.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s23, "Slide 23 trình bày cấu trúc Pipeline học máy phân tán Spark MLlib (Hình 3.5): Dữ liệu đầu vào lần lượt đi qua Missing Indicator, Imputer điền trung vị, StringIndexer và OneHotEncoder để mã hóa nhãn quận huyện, VectorAssembler gom thành vector đặc trưng, và StandardScaler chuẩn hóa phương sai trước khi đưa vào thuật toán hồi quy.")

# ==============================================================================
# SLIDE 24: CƠ SỞ TOÁN HỌC & ĐIỀU CHUẨN L2
# ==============================================================================
s24 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s24, "Huấn Luyện Học Máy", "Cơ Sở Toán Học: Hồi Quy Điều Chuẩn Ridge (L2)", "Phương trình tối ưu hóa hàm mất mát và cơ chế triệt tiêu hiện tượng đa cộng tuyến", 24)

cards_s24 = [
    ("Hàm Mất Mát Ridge Regression", "Phương trình hàm mục tiêu cần cực tiểu hóa:\n`L(w) = (1/2n) * Σ(yᵢ - wᵀxᵢ)² + (λ/2) * ||w||₂²`\nTrong đó thành phần thứ nhất đo lường sai số dự đoán, thành phần thứ hai phạt độ lớn của trọng số w.", BLUE_ACCENT),
    ("Kiểm Soát Đa Cộng Tuyến (Multicollinearity)", "Thuộc tính diện tích và số phòng ngủ thường có tương quan đồng biến rất mạnh. Thành phần phạt L2 thu nhỏ các trọng số về gần 0, ngăn trọng số bùng nổ mất kiểm soát.", ORANGE_ACCENT),
    ("Nghiệm Đóng & Gradient Descent", "Có thể giải bằng nghiệm giải tích đóng:\n`w = (XᵀX + λI)⁻¹ Xᵀy`\nhoặc tối ưu hóa lặp bằng L-BFGS trong Spark MLlib, đảm bảo hội tụ toàn cục với chi phí tính toán tối ưu.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s24):
    x = Inches(0.8 + i * 4.0)
    add_card(s24, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s24.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Cơ Sở 0{i+1}"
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

add_speaker_notes(s24, "Cơ sở toán học ở slide 24: Hồi quy Ridge Regression tối ưu hóa hàm mất mát gồm bình phương sai số MSE cộng với số hạng điều chuẩn L2 lambda nhân chuẩn bậc hai của vector trọng số. Điều này giúp khống chế hiện tượng đa cộng tuyến khi diện tích và số phòng ngủ tương quan cao, đồng thời giải được nghiệm tối ưu ổn định trên Spark.")

# ==============================================================================
# SLIDE 25: ĐÁNH GIÁ & LỰA CHỌN MÔ HÌNH (VALIDATION)
# ==============================================================================
s25 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s25, "Huấn Luyện Học Máy", "Đánh Giá & Lựa Chọn Mô Hình (Tập Validation)", "Thực nghiệm đối chiếu 9 Pipeline để chọn ra cấu hình tối ưu nhất cho từng phân khúc", 25)

val_table = [
    ("Mô hình thực nghiệm", "Loại hình áp dụng", "Thuật toán học máy", "MAE (Tỷ VND)", "RMSE (Tỷ VND)", "Đánh giá lựa chọn"),
    ("Baseline Median", "Nhà riêng", "Trung vị theo nhóm", "3,828", "8,143", "Mốc tham chiếu cơ sở"),
    ("house_lr (L2)", "Nhà riêng", "Linear Regression (L2)", "2,757", "9,866", "CHỌN (MAE thấp nhất, ổn định)"),
    ("house_rf", "Nhà riêng", "Random Forest Regressor", "3,124", "10,210", "Loại (MAE cao hơn LR 13%)"),
    ("house_gbt", "Nhà riêng", "Gradient-Boosted Trees", "2,980", "9,950", "Loại (Chi phí suy luận cao)"),
    ("Baseline Median", "Căn hộ", "Trung vị theo nhóm", "2,852", "27,243", "Mốc tham chiếu cơ sở"),
    ("apartment_lr (L2)", "Căn hộ", "Linear Regression (L2)", "1,503", "43,313", "CHỌN (MAE thấp nhất, tối ưu)"),
    ("apartment_rf", "Căn hộ", "Random Forest Regressor", "1,890", "44,120", "Loại (Overfitting cục bộ)"),
    ("apartment_gbt", "Căn hộ", "Gradient-Boosted Trees", "1,675", "43,890", "Loại (Suy luận online chậm)")
]
tbl_shape = s25.shapes.add_table(len(val_table), 6, Inches(0.8), Inches(2.0), Inches(11.73), Inches(4.5))
tbl = tbl_shape.table
tbl.columns[0].width = Inches(1.8)
tbl.columns[1].width = Inches(1.5)
tbl.columns[2].width = Inches(2.7)
tbl.columns[3].width = Inches(1.5)
tbl.columns[4].width = Inches(1.5)
tbl.columns[5].width = Inches(2.73)
for r_idx, row in enumerate(val_table):
    for c_idx, val in enumerate(row):
        cell = tbl.cell(r_idx, c_idx)
        cell.text = val
        p = cell.text_frame.paragraphs[0]
        p.font.name = "Arial"
        if r_idx == 0:
            p.font.bold = True
            p.font.size = Pt(10)
            p.font.color.rgb = WHITE
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY
        elif "CHỌN" in val or r_idx in [2, 6]:
            p.font.bold = True
            p.font.size = Pt(9.5)
            p.font.color.rgb = NAVY
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(220, 252, 231)
        else:
            p.font.size = Pt(9.5)
            p.font.color.rgb = SLATE
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else LIGHT_GRAY

add_speaker_notes(s25, "Slide 25 ghi nhận kết quả so sánh 9 Pipeline trên tập Validation: Đối với Nhà riêng, house_lr đạt MAE thấp nhất là 2,757 tỷ; đối với Căn hộ, apartment_lr đạt MAE tối ưu 1,503 tỷ. Random Forest và GBT tuy phức tạp hơn nhưng trên dữ liệu thưa lại bị overfit cục bộ và tốn tài nguyên suy luận. Vì vậy, Linear Regression có điều chuẩn L2 chính thức được chọn.")

# ==============================================================================
# SLIDE 26: ĐÁNH GIÁ TRÊN TEST SET (HÌNH 3.6)
# ==============================================================================
s26 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s26, "Huấn Luyện Học Máy", "Đánh Giá Trên Tập Kiểm Thử Độc Lập (Test Set)", "Khóa kết quả khách quan: MAE Nhà riêng giảm 36,73%, MAE Căn hộ giảm 58,47%", 26)

fig_path = ROOT / "artifacts/figures/model_test_mae.png"
if fig_path.exists():
    s26.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s26, "Đánh giá trên tập Kiểm thử độc lập (Test Set) ở slide 26 (Hình 3.6): Đây là tập dữ liệu chưa từng xuất hiện trong quá trình huấn luyện. Kết quả chứng minh tính vượt trội: Mô hình Nhà riêng giảm MAE 36,73% so với Baseline; mô hình Căn hộ giảm MAE tới 58,47% (từ 3,36 tỷ xuống 1,39 tỷ). Hệ số xác định R2 đạt 0,740, chứng tỏ mô hình có độ tin cậy rất cao.")

# ==============================================================================
# SLIDE 27: PHÂN TÍCH SAI SỐ & SCATTER PLOTS (HÌNH 3.7 & 3.8)
# ==============================================================================
s27 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s27, "Huấn Luyện Học Máy", "Phân Tích Sai Số Thực Nghiệm & Đồ Thị Phân Tán", "Tương quan bám sát đường chéo 45 độ giữa Giá rao thực tế và Giá dự đoán", 27)

fig_house = ROOT / "artifacts/figures/scatter_house.png"
fig_apt = ROOT / "artifacts/figures/scatter_apartment.png"
if fig_house.exists():
    s27.shapes.add_picture(str(fig_house), Inches(0.8), Inches(2.0), width=Inches(5.6))
if fig_apt.exists():
    s27.shapes.add_picture(str(fig_apt), Inches(6.8), Inches(2.0), width=Inches(5.6))

add_speaker_notes(s27, "Slide 27 phân tích đồ thị Scatter Plot: Bên trái là Nhà riêng, bên phải là Căn hộ. Các điểm dữ liệu bám sát đường chéo 45 độ lý tưởng, đặc biệt là ở phân khúc phổ thông từ 2 đến 6 tỷ đồng. Ở phân khúc trên 15 tỷ, biên độ phân tán rộng hơn do các yếu tố phong thủy và nội thất xa xỉ chi phối, đúng với thực tế thị trường.")

# ==============================================================================
# SLIDE 28: DỊCH VỤ SUY LUẬN TRỰC TUYẾN FASTAPI
# ==============================================================================
s28 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s28, "Triển Khai & Phục Vụ Trực Tuyến", "Dịch Vụ Phục Vụ Trực Tuyến Qua FastAPI Backend", "Độ trễ suy luận tức thì (≈ 0,45 giây/lượt) với cơ chế bảo vệ luồng an toàn trên Windows", 28)

cards_s28 = [
    ("Tách Biệt Khởi Động Spark", "Hệ thống không khởi động cụm Spark trong từng HTTP request vì sẽ gây độ trễ 5 - 10 giây. Thay vào đó, toàn bộ trọng số w và vector scaler được xuất thành artifact nhẹ tải sẵn lên RAM.", BLUE_ACCENT),
    ("Độ Trễ Suy Luận 0,45 Giây", "Khi nhận request, FastAPI chỉ thực hiện phép nhân ma trận dot product và trả ngay kết quả định giá kèm dải tham khảo sai số trong vòng chưa đầy nửa giây.", ORANGE_ACCENT),
    ("Cơ Chế Single-Thread Lock", "Áp dụng cơ chế khóa đơn luồng (`lock.acquire`) tại tầng inference engine để triệt tiêu hiện tượng tranh chấp tài nguyên bộ nhớ trên môi trường Windows đa luồng.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s28):
    x = Inches(0.8 + i * 4.0)
    add_card(s28, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s28.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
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

add_speaker_notes(s28, "Về tầng phục vụ trực tuyến ở slide 28: Nhóm sử dụng FastAPI. Thay vì gọi Spark cho mỗi request gây độ trễ hàng chục giây, FastAPI tải sẵn các trọng số đã được Spark huấn luyện vào RAM, thực hiện phép nhân ma trận trong 0,45 giây và trả kết quả về cho client. Đồng thời, cơ chế khóa luồng bảo vệ hệ thống chạy ổn định 100% trên Windows.")

# ==============================================================================
# SLIDE 29: HẠN CHẾ & THÁCH THỨC THỰC TẾ
# ==============================================================================
s29 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s29, "Đánh Giá Thực Tiễn", "Hạn Chế Của Đề Tài & Bài Học Kinh Nghiệm", "Đánh giá khách quan các giới hạn của dữ liệu và bài học thực tiễn rút ra", 29)

cards_s29 = [
    ("Hạn Chế Dữ Liệu Rao Bán", "Dữ liệu dựa trên giá chào bán (Asking Price), chưa có dữ liệu giao dịch công chứng thuế. Thiếu các trường đặc thù như độ rộng hẻm, tình trạng pháp lý sổ hồng và phong thủy.", ORANGE_ACCENT),
    ("Bài Học Về Dữ Liệu Lớn", "Làm sạch dữ liệu và khử trùng lặp đóng vai trò quyết định 80% thành công của mô hình Big Data. Mô hình tuyến tính có điều chuẩn L2 giải thích tốt và bền vững hơn cây sâu trên dữ liệu thưa.", BLUE_ACCENT),
    ("Định Hướng Nâng Cấp Tương Lai", "Tích hợp mô hình NLP Transformer (PhoBERT) để trích xuất sâu các thông tin hẻm xe hơi, nội thất từ văn bản mô tả; mở rộng liên kết cơ sở dữ liệu đồ thị Graph Database cho tiện ích trường học, bệnh viện.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s29):
    x = Inches(0.8 + i * 4.0)
    add_card(s29, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s29.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"Đánh Giá 0{i+1}"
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

add_speaker_notes(s29, "Slide 29 nhìn nhận thẳng thắn các ranh giới: Đề tài học trên giá rao chào bán chứ chưa tiếp cận được giá giao dịch công chứng thật, và còn thiếu một số trường vị trí hẻm. Bài học lớn nhất là làm sạch dữ liệu chiếm 80% thành công. Hướng phát triển tiếp theo là dùng NLP PhoBERT để trích xuất sâu thông tin từ text mô tả.")

# ==============================================================================
# SLIDE 30: TỔNG KẾT CÔNG NGHỆ CỐT LÕI
# ==============================================================================
s30 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s30, "Tổng Kết Đề Tài", "Tổng Kết Công Nghệ Cốt Lõi Trong Hệ Thống", "Bảng tổng hợp vai trò cụ thể của từng công nghệ trong chuỗi kiến trúc Big Data hoàn chỉnh", 30)

tech_summary = [
    ("Công nghệ sử dụng", "Tầng kiến trúc", "Vai trò và nhiệm vụ cốt lõi trong đề tài"),
    ("Apache Spark 3.5", "Big Data Engine (Offline)", "Xử lý phân tán tập dữ liệu 3,5 triệu dòng, tối ưu hóa truy vấn Catalyst Optimizer"),
    ("Apache Parquet & Snappy", "Lưu trữ dạng cột (Storage)", "Lưu trữ dữ liệu cột nén Snappy, giảm 75% dung lượng đĩa, hỗ trợ đọc nhanh"),
    ("Java Adapter (Custom)", "Tương thích hệ điều hành", "Biên dịch ProjectLocalFileSystem.java giải quyết lỗi quyền hạn POSIX trên Windows"),
    ("Spark MLlib", "Học máy phân tán (ML)", "Pipeline tiền xử lý đặc trưng và thuật toán Hồi quy tuyến tính có điều chuẩn L2"),
    ("FastAPI Backend", "Phục vụ trực tuyến (Serving)", "Cung cấp API suy luận thời gian thực độ trễ 0,45s với cơ chế khóa bảo vệ luồng"),
    ("Pytest Automation", "Đảm bảo chất lượng (QA)", "Kiểm thử tự động toàn diện: 41/41 API tests và 63/63 Math tests đạt 100% PASS")
]
tbl_shape = s30.shapes.add_table(len(tech_summary), 3, Inches(0.8), Inches(2.0), Inches(11.73), Inches(4.5))
tbl = tbl_shape.table
tbl.columns[0].width = Inches(2.8)
tbl.columns[1].width = Inches(3.0)
tbl.columns[2].width = Inches(5.93)
for r_idx, row in enumerate(tech_summary):
    for c_idx, val in enumerate(row):
        cell = tbl.cell(r_idx, c_idx)
        cell.text = val
        p = cell.text_frame.paragraphs[0]
        p.font.name = "Arial"
        if r_idx == 0:
            p.font.bold = True
            p.font.size = Pt(11)
            p.font.color.rgb = WHITE
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY
        else:
            p.font.size = Pt(10)
            if c_idx == 0:
                p.font.bold = True
                p.font.color.rgb = BLUE_ACCENT
            else:
                p.font.color.rgb = SLATE
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else LIGHT_GRAY

add_speaker_notes(s30, "Slide 30 tổng hợp toàn bộ các công nghệ cốt lõi của đề tài: Apache Spark và Parquet phụ trách lưu trữ và ETL phân tán; bộ Adapter Java tùy biến giải quyết rào cản Windows; Spark MLlib đảm nhiệm học máy hồi quy điều chuẩn L2; và FastAPI phụ trách phục vụ trực tuyến. Tất cả đều được bảo đảm chất lượng bởi bộ kiểm thử tự động Pytest.")

# ==============================================================================
# SLIDE 31: CẢM ƠN & HỎI ĐÁP (Q&A)
# ==============================================================================
s31 = prs.slides.add_slide(BLANK_LAYOUT)
set_slide_background(s31, RGBColor(15, 23, 42)) # Deep Slate Dark Background

add_card(s31, Inches(1.0), Inches(0.9), Inches(11.333), Inches(5.7), bg_color=RGBColor(30, 41, 59), border_color=RGBColor(51, 65, 85))

tb31 = s31.shapes.add_textbox(Inches(1.5), Inches(1.5), Inches(10.333), Inches(4.5))
tf31 = tb31.text_frame
tf31.word_wrap = True

p = tf31.paragraphs[0]
p.text = "TỔNG KẾT BÁO CÁO ĐỒ ÁN MÔN HỌC"
p.font.name = "Arial"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = RGBColor(56, 189, 248)

p = tf31.add_paragraph()
p.text = "XIN CHÂN THÀNH CẢM ƠN QUÝ THẦY CÔ VÀ CÁC BẠN ĐÃ LẮNG NGHE!"
p.font.name = "Arial"
p.font.size = Pt(21)
p.font.bold = True
p.font.color.rgb = WHITE
p.space_before = Pt(16)

p = tf31.add_paragraph()
p.text = "Nhóm 18 xin gửi lời tri ân sâu sắc nhất đến ThS. Phan Thị Ngọc Mai đã tận tình hướng dẫn và đồng hành cùng nhóm trong suốt quá trình hoàn thành đồ án.\n\nNhóm kính mời Quý Thầy Cô trong Hội đồng đặt câu hỏi và đóng góp ý kiến để đề tài được hoàn thiện hơn nữa."
p.font.name = "Arial"
p.font.size = Pt(13)
p.font.color.rgb = RGBColor(226, 232, 240)
p.space_before = Pt(16)

p = tf31.add_paragraph()
p.text = "HỎI & ĐÁP (Q&A SESSION) — NHÓM 18 SẴN SÀNG TRẢ LỜI"
p.font.name = "Arial"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = RGBColor(251, 191, 36) # Amber
p.space_before = Pt(20)

add_speaker_notes(s31, "Để kết lại bài thuyết trình, Nhóm 18 xin chân thành cảm ơn ThS. Phan Thị Ngọc Mai cùng Quý Thầy Cô trong Hội đồng đã dành thời gian theo dõi. Nhóm đã làm chủ trọn vẹn chuỗi công nghệ Big Data phân tán từ ETL, Parquet, MLlib đến Web Serving. Chúng em xin kính mời Quý Thầy Cô đặt câu hỏi để nhóm có cơ hội làm rõ hơn các nội dung kỹ thuật. Nhóm xin trân trọng cảm ơn!")

# Save to PowerPoint
saved_path = OUTPUT_PPTX
try:
    prs.save(str(OUTPUT_PPTX))
    print(f"Successfully generated pure theory PPTX: {OUTPUT_PPTX.name} ({len(prs.slides)} slides)")
except PermissionError:
    saved_path = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18_THUYET_TRINH_CHUAN.pptx"
    prs.save(str(saved_path))
    print(f"[!] File {OUTPUT_PPTX.name} is currently open in WPS Office. Saved successfully to: {saved_path.name} ({len(prs.slides)} slides)")

# Mirror to Open Design project & HTML deck
print("\nUpdating OpenDesign interactive deck...")
SLIDES_HTML_DIR = ROOT / "deliverables/slides"
SLIDES_HTML_DIR.mkdir(parents=True, exist_ok=True)

html_content = """<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Báo Cáo Đồ Án Nhập Môn Dữ Liệu Lớn — Nhóm 18</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        body { font-family: 'Inter', sans-serif; background-color: #0f172a; }
        .slide-aspect { aspect-ratio: 16 / 9; }
    </style>
</head>
<body class="flex flex-col items-center justify-center min-h-screen p-4 text-slate-800 bg-slate-950">

    <div class="w-full max-w-6xl flex justify-between items-center mb-3 text-slate-300 text-sm px-2">
        <div class="font-semibold text-blue-400">NHÓM 18 — BIG DATA APACHE SPARK (31 SLIDES THUYẾT TRÌNH CHUẨN)</div>
        <div class="flex items-center space-x-3">
            <span>Dùng phím <kbd class="px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-xs font-mono">←</kbd> <kbd class="px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-xs font-mono">→</kbd> để chuyển slide</span>
            <button id="toggleNotesBtn" class="px-3 py-1 bg-blue-600 hover:bg-blue-500 text-white rounded text-xs font-medium transition">Hiện Ghi Chú (Phím N)</button>
        </div>
    </div>

    <!-- Presentation Canvas -->
    <div class="relative w-full max-w-6xl slide-aspect bg-white rounded-xl shadow-2xl overflow-hidden border border-slate-700 p-8 flex flex-col justify-between">
        <div>
            <div id="slideCategory" class="text-xs font-bold uppercase tracking-wider text-blue-600">BỐI CẢNH & ĐẶT VẤN ĐỀ</div>
            <h1 id="slideTitle" class="text-3xl font-extrabold text-blue-950 mt-1">Bài Toán Dưới Góc Nhìn Học Máy</h1>
            <div id="slideSubtitle" class="text-slate-500 text-sm mt-1">Mô hình hóa bài toán định giá tự động dưới dạng học có giám sát trên dữ liệu quy mô lớn</div>
            
            <div id="slideBody" class="mt-6 p-6 bg-slate-50 border border-slate-200 rounded-xl text-slate-700 text-sm leading-relaxed">
                <!-- Dynamic body content -->
            </div>
        </div>

        <div class="flex justify-between items-center text-xs text-slate-400 border-t border-slate-200 pt-3">
            <span>Đại học Công Thương TP.HCM (HUIT) — Đồ Án Nhập Môn Dữ Liệu Lớn</span>
            <span id="slideCounterBadge" class="font-bold text-blue-700">Slide 1 / 31</span>
        </div>
    </div>

    <!-- Controls & Speaker Notes Drawer -->
    <div class="w-full max-w-6xl mt-3 flex flex-col space-y-2">
        <div class="flex justify-between items-center text-slate-400 text-sm">
            <button id="prevBtn" class="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-white rounded-lg font-medium transition flex items-center space-x-1">
                <span>◀ Trước</span>
            </button>
            <div id="counter" class="font-semibold text-slate-200">Slide 1 / 31</div>
            <button id="nextBtn" class="px-4 py-2 bg-blue-600 hover:bg-blue-500 text-white rounded-lg font-medium transition flex items-center space-x-1">
                <span>Sau ▶</span>
            </button>
        </div>

        <div id="notesDrawer" class="hidden bg-slate-900 border border-slate-800 rounded-xl p-4 text-slate-300 text-sm shadow-inner">
            <div class="flex items-center space-x-2 text-xs font-bold uppercase tracking-wider text-amber-400 mb-1">
                <span>🎙️ KỊCH BẢN THUYẾT TRÌNH (SPEAKER NOTES):</span>
            </div>
            <p id="speakerNotesText" class="leading-relaxed text-slate-200"></p>
        </div>
    </div>

    <script>
        const totalSlides = 31;
        let currentSlide = 1;

        const slidesData = [
"""

for idx, slide in enumerate(prs.slides):
    notes = slide.notes_slide.notes_text_frame.text.replace('"', '\\"').replace('\n', ' ') if slide.has_notes_slide else ""
    title = slide.shapes.title.text.replace('"', '\\"') if slide.shapes.title and slide.shapes.title.text else f"Slide {idx+1}"
    html_content += f"""            {{ index: {idx+1}, title: "{title}", notes: "{notes}" }},\n"""

html_content += """        ];

        function updateSlide() {
            document.getElementById('counter').innerText = `Slide ${currentSlide} / ${totalSlides}`;
            document.getElementById('slideCounterBadge').innerText = `Slide ${currentSlide} / ${totalSlides}`;
            const s = slidesData[currentSlide - 1];
            document.getElementById('slideTitle').innerText = s?.title || 'Báo Cáo Đồ Án Big Data';
            document.getElementById('speakerNotesText').innerText = s?.notes || "Không có ghi chú.";
            
            document.getElementById('slideBody').innerHTML = `
                <p class="font-semibold text-slate-800 mb-2">Trích xuất nội dung học thuật từ file Word chuẩn <code>NguyenHoangThanhTy_LeMinhHoai.docx</code>:</p>
                <p class="text-slate-600 leading-relaxed">Nội dung đầy đủ, sơ đồ kiến trúc và bảng số liệu của slide này đã được kết xuất sẵn sàng trong tệp PowerPoint <code>deliverables/BAO_CAO_DO_AN_NHOM18_THUYET_TRINH.pptx</code>. Bạn có thể mở trực tiếp trong PowerPoint để trình chiếu với đầy đủ sơ đồ và kịch bản thuyết trình.</p>
            `;
        }

        document.getElementById('prevBtn').onclick = () => { if (currentSlide > 1) { currentSlide--; updateSlide(); } };
        document.getElementById('nextBtn').onclick = () => { if (currentSlide < totalSlides) { currentSlide++; updateSlide(); } };
        
        document.getElementById('toggleNotesBtn').onclick = () => {
            document.getElementById('notesDrawer').classList.toggle('hidden');
        };

        window.onkeydown = (e) => {
            if (e.key === "ArrowLeft" && currentSlide > 1) { currentSlide--; updateSlide(); }
            else if ((e.key === "ArrowRight" || e.key === " ") && currentSlide < totalSlides) { currentSlide++; updateSlide(); }
            else if (e.key === "n" || e.key === "N") { document.getElementById('notesDrawer').classList.toggle('hidden'); }
        };

        updateSlide();
    </script>
</body>
</html>
"""

html_file = SLIDES_HTML_DIR / "index.html"
with open(html_file, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Saved HTML deck.")

# Mirror to Open Design project folder
OD_PROJECT_DIR = Path("C:/Users/ASUS/AppData/Roaming/Open Design/namespaces/release-stable-win/data/projects/slide-bao-cao-bigdata-nhom18")
try:
    OD_PROJECT_DIR.mkdir(parents=True, exist_ok=True)
    with open(OD_PROJECT_DIR / "index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    with open(OD_PROJECT_DIR / "index.html.artifact.json", "w", encoding="utf-8") as f:
        f.write('{"title": "Slide Báo Cáo Big Data Nhóm 18", "type": "deck"}')
    print("Updated Open Design project mirror successfully!")
except Exception as e:
    print("Notice on OD copy:", e)

print("\nFINISH: All 31 theory-focused slides generated perfectly!")
