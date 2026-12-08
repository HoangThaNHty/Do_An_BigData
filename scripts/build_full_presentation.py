import sys
import os
import shutil
from pathlib import Path
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path("d:/slider/real-estate-bigdata").resolve()
OUTPUT_PPTX = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18_THUYET_TRINH.pptx"
SLIDES_HTML_DIR = ROOT / "deliverables/slides"
SLIDES_HTML_DIR.mkdir(parents=True, exist_ok=True)

prs = pptx.Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color Palette
NAVY = RGBColor(30, 58, 138)        # #1E3A8A
SLATE = RGBColor(15, 23, 42)        # #0F172A
GRAY_TEXT = RGBColor(71, 85, 105)   # #475569
LIGHT_GRAY = RGBColor(241, 245, 249)# #F1F5F9
BORDER_COLOR = RGBColor(203, 213, 225) # #CBD5E1
BLUE_ACCENT = RGBColor(37, 99, 235) # #2563EB
ORANGE_ACCENT = RGBColor(217, 119, 6)# #D97706
GREEN_ACCENT = RGBColor(22, 163, 74)# #16A34A
WHITE = RGBColor(255, 255, 255)
BLANK_LAYOUT = prs.slide_layouts[6]

def set_slide_background(slide, color=WHITE):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_header(slide, category, title, subtitle="", slide_num=1, total=31):
    set_slide_background(slide, WHITE)
    
    # Category Pill
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.4))
    tf_cat = cat_box.text_frame
    tf_cat.word_wrap = True
    tf_cat.margin_left = tf_cat.margin_top = tf_cat.margin_right = tf_cat.margin_bottom = 0
    p_cat = tf_cat.paragraphs[0]
    p_cat.text = category.upper()
    p_cat.font.name = "Arial"
    p_cat.font.size = Pt(10)
    p_cat.font.bold = True
    p_cat.font.color.rgb = BLUE_ACCENT
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.7), Inches(0.6))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(22)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY
    
    # Subtitle
    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.35), Inches(11.7), Inches(0.4))
        tf_s = sub_box.text_frame
        tf_s.word_wrap = True
        tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
        p_s = tf_s.paragraphs[0]
        p_s.text = subtitle
        p_s.font.name = "Arial"
        p_s.font.size = Pt(12)
        p_s.font.color.rgb = GRAY_TEXT

    # Footer
    footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.0), Inches(11.7), Inches(0.3))
    tf_f = footer_box.text_frame
    tf_f.margin_left = tf_f.margin_top = tf_f.margin_right = tf_f.margin_bottom = 0
    p_f = tf_f.paragraphs[0]
    p_f.text = f"Đồ Án Nhập Môn Dữ Liệu Lớn — Nhóm 18 (HUIT 2026)    |    Trang {slide_num}/{total}"
    p_f.font.name = "Arial"
    p_f.font.size = Pt(9)
    p_f.font.color.rgb = RGBColor(148, 163, 184)

def add_card(slide, left, top, width, height, bg_color=LIGHT_GRAY, border_color=BORDER_COLOR):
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

print("Generating slides...")

# ==============================================================================
# SLIDE 1: BÌA ĐỀ TÀI
# ==============================================================================
s1 = prs.slides.add_slide(BLANK_LAYOUT)
set_slide_background(s1, RGBColor(15, 23, 42)) # Dark Navy background for title

# Decorative card
c1 = add_card(s1, Inches(1.0), Inches(1.0), Inches(11.333), Inches(5.5), bg_color=RGBColor(30, 41, 59), border_color=RGBColor(51, 65, 85))

tb1 = s1.shapes.add_textbox(Inches(1.5), Inches(1.4), Inches(10.333), Inches(4.7))
tf1 = tb1.text_frame
tf1.word_wrap = True

p = tf1.paragraphs[0]
p.text = "TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP. HỒ CHÍ MINH (HUIT)"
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
p.font.color.rgb = RGBColor(56, 189, 248) # Cyan accent
p.space_before = Pt(14)

p = tf1.add_paragraph()
p.text = "PHÂN TÍCH DỮ LIỆU TIN ĐĂNG VÀ XÂY DỰNG HỆ THỐNG ƯỚC TÍNH GIÁ RAO BÁN NHÀ Ở TẠI TP. HỒ CHÍ MINH BẰNG APACHE SPARK"
p.font.name = "Arial"
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = WHITE
p.space_before = Pt(10)

p = tf1.add_paragraph()
p.text = "Giảng viên hướng dẫn: ThS. Phan Thị Ngọc Mai\nLớp học phần: 14DHTH06\nNhóm sinh viên thực hiện: Nhóm 18\n• Nguyễn Hoàng Thành Tỷ — MSSV: 2001230872 (Trưởng nhóm)\n• Lê Minh Hoài — MSSV: 2001230256"
p.font.name = "Arial"
p.font.size = Pt(12)
p.font.color.rgb = RGBColor(226, 232, 240)
p.space_before = Pt(18)

add_speaker_notes(s1, "Kính chào Thầy Cô và các bạn. Hôm nay Nhóm 18 xin được đại diện báo cáo đồ án kết thúc môn Nhập môn Dữ liệu lớn với đề tài: 'Phân tích dữ liệu tin đăng và xây dựng hệ thống ước tính giá rao bán nhà ở tại TP.HCM bằng Apache Spark'. Đồ án do ThS. Phan Thị Ngọc Mai hướng dẫn, được thực hiện bởi hai thành viên là Nguyễn Hoàng Thành Tỷ và Lê Minh Hoài. Bài thuyết trình sẽ tập trung làm rõ cách thức xử lý dòng dữ liệu lớn hơn 3,5 triệu tin thô qua Apache Spark và đóng gói thành hệ thống web phục vụ người dùng trong thời gian thực.")

# ==============================================================================
# SLIDE 2: BỐI CẢNH VÀ ĐỘNG LỰC NGHIÊN CỨU
# ==============================================================================
s2 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s2, "Phần I: Bối cảnh & Đặt vấn đề", "Bối Cảnh Thị Trường & Động Lực Nghiên Cứu", "Thị trường bất động sản TP.HCM và nhu cầu cấp thiết về một công cụ định giá tự động khách quan", 2)

cards_s2 = [
    ("Đô Thị Hóa Cực Nhanh", "TP.HCM có quy mô hơn 10 triệu dân. Nhu cầu an cư và giao dịch mua bán nhà riêng, căn hộ chung cư diễn ra vô cùng sôi động nhưng phân mảnh.", BLUE_ACCENT),
    ("Bùng Nổ Tin Đăng Trực Tuyến", "Hàng triệu tin rao bán xuất hiện liên tục trên các cổng thông tin, mạng xã hội và diễn đàn, tạo nên một biển thông tin khổng lồ.", ORANGE_ACCENT),
    ("Bất Cân Xứng Thông Tin", "Người mua nhà phổ thông thiếu công cụ kiểm chứng khách quan; mức giá chào bán dễ bị thổi phồng, tạo áp lực tài chính nặng nề.", GREEN_ACCENT)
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
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_before = Pt(10)
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(8)

add_speaker_notes(s2, "Mở đầu phần bối cảnh: TP.HCM là đại đô thị hơn 10 triệu dân, nhu cầu sở hữu nhà ở luôn ở mức rất cao. Tuy nhiên, thị trường tin đăng trực tuyến phát triển bùng nổ kéo theo tình trạng nhiễu loạn thông tin. Người mua nhà, đặc biệt là các bạn trẻ và hộ gia đình trẻ, rất khó xác định được giá trị thực tế của một căn nhà, từ đó dễ rơi vào bẫy giá ảo. Đây chính là động lực thôi thúc nhóm xây dựng một hệ thống xử lý dữ liệu lớn để mang lại sự minh bạch cho thị trường.")

# ==============================================================================
# SLIDE 3: BÀI TOÁN DƯỚI GÓC NHÌN DỮ LIỆU LỚN (4V)
# ==============================================================================
s3 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s3, "Phần I: Bối cảnh & Đặt vấn đề", "Bản Chất Dữ Liệu Lớn: Phân Tích 4V", "Tập dữ liệu tin đăng bất động sản thể hiện đầy đủ 4 đặc trưng cốt lõi của bài toán Big Data", 3)

v4_items = [
    ("Volume (Khối lượng lớn)", "3.535.474 bản ghi thô từ nguồn `oceanNG`, kích thước nén Parquet lên tới hàng trăm MB, vượt quá khả năng xử lý mượt mà của Excel/Pandas truyền thống.", BLUE_ACCENT),
    ("Velocity (Tốc độ sinh dữ liệu)", "Tin đăng được sản sinh liên tục 24/7. Hàng nghìn tin được tạo mới, cập nhật giá hoặc đẩy top (up-top) mỗi ngày.", ORANGE_ACCENT),
    ("Variety (Tính đa dạng)", "Dữ liệu pha trộn giữa loại hình Bán, Thuê, Dự án, Đất nền; kết hợp giữa số học (giá, diện tích) và văn bản tự do không cấu trúc.", GREEN_ACCENT),
    ("Veracity (Độ tin cậy & Nhiễu)", "Tỷ lệ tin ảo, tin rác, tin trùng lặp chiếm hơn 90%. Đây là thách thức kỹ thuật lớn nhất buộc phải dùng Spark ETL để làm sạch.", NAVY)
]
for i, (title, desc, color) in enumerate(v4_items):
    x = Inches(0.8 + (i % 2) * 6.0)
    y = Inches(2.0 + (i // 2) * 2.4)
    add_card(s3, x, y, Inches(5.73), Inches(2.2))
    tb = s3.shapes.add_textbox(x + Inches(0.3), y + Inches(0.2), Inches(5.13), Inches(1.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(11)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(6)

add_speaker_notes(s3, "Bài toán này thỏa mãn hoàn hảo 4 chữ V của Big Data: Thứ nhất là Volume với hơn 3,5 triệu dòng dữ liệu tin đăng thô. Thứ hai là Velocity khi các tin rao được làm mới liên tục 24/7. Thứ ba là Variety do dữ liệu pha trộn nhiều phân khúc và các trường mô tả phi cấu trúc. Và thứ tư, quan trọng nhất là Veracity - độ tin cậy của tin đăng rất thấp với vô số tin rác và giá mồi nhử. Để xử lý triệt để 4 yếu tố này, giải pháp điện toán phân tán như Apache Spark là lựa chọn bắt buộc.")

# ==============================================================================
# SLIDE 4: THÁCH THỨC CHẤT LƯỢNG TIN ĐĂNG & GIÁ ẢO
# ==============================================================================
s4 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s4, "Phần I: Bối cảnh & Đặt vấn đề", "Thách Thức Chất Lượng Tin Đăng & Hiện Tượng Giá Ảo", "Nhận diện 3 vấn nạn phổ biến trên thị trường tin rao bất động sản trực tuyến", 4)

cards_s4 = [
    ("1. Vấn Nạn Giá Ảo Trả Trước (Bait Pricing)", "Môi giới chỉ đăng giá tiền đặt cọc (ví dụ: 500 triệu cho căn nhà 5 tỷ) nhằm câu khách gọi điện. Nếu mô hình học máy học phải các tin này sẽ bị kéo lệch sai số nghiêm trọng.", ORANGE_ACCENT),
    ("2. Tin Trùng Lặp Hàng Loạt (Duplicates)", "Một bất động sản được hàng chục môi giới sao chép và đăng lại hàng trăm lần cùng tháng với mô tả giống nhau, gây thiên lệch trọng số thống kê.", BLUE_ACCENT),
    ("3. Nghịch Lý Giá Rao vs Giá Giao Dịch", "Giá rao bán (Asking Price) luôn cao hơn giá chốt thực tế từ 5-15% do tâm lý bớt lộc, đòi hỏi mô hình phải có cơ chế hiệu chuẩn sai số (Calibration Range).", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s4):
    x = Inches(0.8 + i * 4.0)
    add_card(s4, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s4.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(10)

add_speaker_notes(s4, "Tại sao chúng ta không thể đưa trực tiếp dữ liệu thô vào huấn luyện? Bởi vì thị trường tin đăng tồn tại 3 cái bẫy chết người: Một là chiêu trò giá ảo trả trước, môi giới chỉ đăng 500 triệu nhưng thực tế là tiền cọc của căn 5 tỷ. Hai là hiện tượng duplicate - một căn nhà được copy paste hàng chục lần. Và ba là chênh lệch giữa giá rao và giá giao dịch thật. Nếu không thiết kế các bộ lọc logic chặt chẽ, mô hình AI sẽ học phải rác và cho ra kết quả dự đoán hoàn toàn vô nghĩa.")

# ==============================================================================
# SLIDE 5: MỤC TIÊU VÀ GIÁ TRỊ CỐT LÕI
# ==============================================================================
s5 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s5, "Phần I: Bối cảnh & Đặt vấn đề", "Mục Tiêu & Giá Trị Đạt Được (KPIs)", "Đối chiếu mục tiêu nghiên cứu học thuật và kết quả đo lường thực nghiệm cụ thể", 5)

kpi_table_data = [
    ("Mục tiêu nghiên cứu", "Chỉ số đo lường (KPIs)", "Kết quả thực tế đạt được", "Đánh giá"),
    ("Xử lý dữ liệu lớn bằng PySpark", "Lọc sạch dữ liệu thô >3,5 triệu dòng", "133.779 tin đạt chuẩn (Cohort core_v1)", "ĐẠT"),
    ("Khử tin rác và kiểm chứng độc lập", "Độ chính xác kiểm chứng mẫu >90%", "Đạt 98,0% (Khoảng tin cậy: 93,0% - 99,5%)", "ĐẠT"),
    ("Mô hình hồi quy Nhà riêng", "Giảm MAE so với Baseline >20%", "MAE giảm 36,73% (Từ 4,66 tỷ xuống 2,95 tỷ)", "VƯỢT"),
    ("Mô hình hồi quy Căn hộ chung cư", "Giảm MAE so với Baseline >25%", "MAE giảm 58,47% (Từ 3,36 tỷ xuống 1,39 tỷ)", "VƯỢT"),
    ("Hệ thống phục vụ trực tuyến", "Độ trễ suy luận API < 1,0 giây", "≈ 0,45 giây / lượt suy luận thời gian thực", "ĐẠT"),
    ("Kiểm thử tự động hệ thống", "100% test cases API và Toán tài chính", "41/41 API tests & 63/63 Math tests PASS", "ĐẠT")
]

rows = len(kpi_table_data)
cols = 4
top = Inches(2.0)
left = Inches(0.8)
width = Inches(11.73)
height = Inches(4.5)

tbl_shape = s5.shapes.add_table(rows, cols, left, top, width, height)
tbl = tbl_shape.table
tbl.columns[0].width = Inches(3.5)
tbl.columns[1].width = Inches(2.8)
tbl.columns[2].width = Inches(4.0)
tbl.columns[3].width = Inches(1.43)

for r_idx, row in enumerate(kpi_table_data):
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
            if c_idx == 3:
                p.font.bold = True
                p.font.color.rgb = GREEN_ACCENT if "ĐẠT" in val or "VƯỢT" in val else ORANGE_ACCENT
            else:
                p.font.color.rgb = SLATE
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else LIGHT_GRAY

add_speaker_notes(s5, "Slide 5 tóm tắt bảng đối chiếu mục tiêu và kết quả thực tế. Nhóm đã đề ra 6 chỉ số KPI rất khắt khe: từ việc lọc sạch hơn 3,5 triệu tin thô thành 133 nghìn tin chuẩn, độ chính xác kiểm chứng mẫu vượt 98%, giảm sai số MAE của mô hình vượt xa chỉ tiêu ban đầu (giảm 36,7% cho nhà riêng và 58,5% cho căn hộ), cho tới độ trễ API đạt dưới nửa giây và 100% test tự động đều vượt qua.")

# ==============================================================================
# SLIDE 6: NGUỒN DỮ LIỆU GỐC OCEANNG
# ==============================================================================
s6 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s6, "Phần II: Bộ dữ liệu & Kiến trúc", "Nguồn Dữ Liệu Gốc oceanNG & Schema 19 Trường", "Tập dữ liệu tin đăng bất động sản lớn tại Việt Nam được lưu trữ dưới dạng 10 phân mảnh Parquet", 6)

add_card(s6, Inches(0.8), Inches(2.0), Inches(4.0), Inches(4.6))
tb = s6.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(3.6), Inches(4.2))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "THỐNG KÊ TỔNG QUAN"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = NAVY

metrics = [
    ("Tổng số bản ghi thô", "3.535.474"),
    ("Số trường thuộc tính", "19 cột"),
    ("Định dạng lưu trữ", "Apache Parquet"),
    ("Môi trường nén", "Snappy"),
    ("Phạm vi không gian", "22 quận/huyện TP.HCM"),
    ("Loại hình quan tâm", "Nhà riêng & Căn hộ")
]
for lbl, val in metrics:
    p = tf.add_paragraph()
    p.text = f"• {lbl}: {val}"
    p.font.size = Pt(11)
    p.font.color.rgb = SLATE
    p.space_before = Pt(8)

# Right Table: Schema breakdown
schema_items = [
    ("Trường dữ liệu", "Kiểu dữ liệu", "Ý nghĩa trong bài toán"),
    ("title, description", "StringType", "Tiêu đề & nội dung mô tả tin (dùng phân loại Regex)"),
    ("price_billion", "DoubleType", "Mức giá rao bán quy đổi sang tỷ VND (Biến mục tiêu Y)"),
    ("area_m2", "DoubleType", "Diện tích sử dụng m² (Đặc trưng liên tục quan trọng nhất)"),
    ("district, ward, street", "StringType", "Thông tin địa lý hành chính (Đặc trưng danh mục không gian)"),
    ("property_type", "StringType", "Loại hình bất động sản: Nhà riêng hoặc Căn hộ"),
    ("bedroom, bathroom, floors", "DoubleType", "Thuộc tính cấu trúc nhà ở (Công năng sử dụng)"),
    ("publish_date", "TimestampType", "Thời gian đăng tin (Dùng để chia tập Temporal Split)")
]
tbl_shape = s6.shapes.add_table(len(schema_items), 3, Inches(5.1), Inches(2.0), Inches(7.43), Inches(4.6))
tbl = tbl_shape.table
tbl.columns[0].width = Inches(2.2)
tbl.columns[1].width = Inches(1.6)
tbl.columns[2].width = Inches(3.63)
for r_idx, row in enumerate(schema_items):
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
        else:
            p.font.size = Pt(9.5)
            p.font.color.rgb = SLATE
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else LIGHT_GRAY

add_speaker_notes(s6, "Đi vào bộ dữ liệu: Nhóm tiếp cận nguồn dữ liệu oceanNG với hơn 3,5 triệu dòng tin rao, cấu trúc gồm 19 trường thuộc tính. Trong đó, chúng ta có trường price_billion làm biến mục tiêu y, trường area_m2 là diện tích, các trường định danh không gian như quận, phường, đường và các trường cấu trúc nhà như số phòng ngủ, phòng tắm. Dữ liệu thời gian publish_date sẽ là cơ sở để chia tập huấn luyện và kiểm thử theo dòng thời gian.")

# ==============================================================================
# SLIDE 7: KIẾN TRÚC TỔNG THỂ HAI PHA (HÌNH 3.1)
# ==============================================================================
s7 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s7, "Phần II: Bộ dữ liệu & Kiến trúc", "Kiến Trúc Tổng Thể Hệ Thống Hai Pha (Two-Phase)", "Phân tách rõ ràng giữa Pha xử lý ngoại tuyến (Spark) và Pha phục vụ trực tuyến (FastAPI & Next.js)", 7)

# Insert Fig 3.1
fig_path = ROOT / "artifacts/figures/s01_system_architecture.png"
if fig_path.exists():
    s7.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s7, "Slide 7 trình bày kiến trúc tổng thể hai pha của đồ án - tương tự như cấu trúc tham khảo chuẩn của các hệ thống Big Data lớn: Pha 1 là Offline Processing chạy bằng Apache Spark, đảm nhiệm toàn bộ việc đọc Parquet thô, làm sạch qua 6 tầng lọc, và huấn luyện mô hình học máy Spark MLlib rồi lưu các artifact trọng số xuống đĩa. Pha 2 là Online Serving, FastAPI backend sẽ load các trọng số này lên để phục vụ suy luận trực tuyến cho giao diện Next.js với độ trễ chỉ 0,45 giây mà không cần gọi lại Spark cho mỗi request.")

# ==============================================================================
# SLIDE 8: MÔI TRƯỜNG PHÂN TÁN SPARK & ADAPTER JAVA
# ==============================================================================
s8 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s8, "Phần II: Bộ dữ liệu & Kiến trúc", "Môi Trường Phân Tán Apache Spark & Giải Pháp Java Adapter", "Tối ưu hóa tính toán phân tán trong bộ nhớ và giải quyết triệt để rào cản Windows POSIX", 8)

cards_s8 = [
    ("Cơ Chế In-Memory & DAG", "Spark lưu trữ dữ liệu trung gian trên RAM (RDD/DataFrame) và xây dựng đồ thị có hướng không chu trình (DAG), áp dụng cơ chế Lazy Evaluation để tối ưu kế hoạch thực thi trước khi tính toán.", BLUE_ACCENT),
    ("Driver & Executors Pipeline", "Driver tiếp nhận câu lệnh, phân rã thành các Stages và Tasks, phân phối đồng thời xuống các lõi CPU xử lý song song trên các phân vùng dữ liệu độc lập.", ORANGE_ACCENT),
    ("Bộ Adapter Java Tùy Biến", "Giải quyết lỗi `winutils.exe` và xung đột quyền hạn POSIX trên Windows bằng cách biên dịch tệp Java `ProjectLocalFileSystem.java`, cho phép Spark chạy cục bộ 100% mượt mà không cần cài Hadoop cụm.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s8):
    x = Inches(0.8 + i * 4.0)
    add_card(s8, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s8.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(10)

add_speaker_notes(s8, "Ở slide 8, chúng ta nói về hạ tầng thực thi: Apache Spark sử dụng cơ chế In-memory computing kết hợp với đồ thị DAG để tối ưu hóa việc biến đổi dữ liệu. Một điểm sáng kỹ thuật rất lớn của nhóm là việc viết và biên dịch bộ Adapter Java 'ProjectLocalFileSystem.java' để giải quyết triệt để lỗi quyền hạn tệp tin POSIX trên hệ điều hành Windows, giúp Spark chạy trơn tru mà không cần cài đặt các gói winutils phức tạp.")

# ==============================================================================
# SLIDE 9: TỐI ƯU HÓA LƯU TRỮ PARQUET & NÉN SNAPPY
# ==============================================================================
s9 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s9, "Phần II: Bộ dữ liệu & Kiến trúc", "Lưu Trữ Dạng Cột Apache Parquet & Nén Snappy", "Tiết kiệm 75% dung lượng đĩa và tăng tốc độ đọc dữ liệu gấp 5–10 lần so với CSV truyền thống", 9)

cards_s9 = [
    ("Kiến Trúc Dạng Cột (Columnar)", "Khác với CSV lưu theo dòng, Parquet nhóm dữ liệu theo cột. Khi câu truy vấn chỉ cần đọc `price_billion` và `area_m2`, Spark chỉ cần nạp đúng 2 cột này lên RAM, bỏ qua 17 cột còn lại.", BLUE_ACCENT),
    ("Nén Snappy Cân Bằng Cao", "Thuật toán nén Snappy của Google được thiết kế đặc biệt cho Big Data: tỷ lệ nén cao nhưng tốn cực ít chu kỳ CPU khi giải nén, tối ưu hóa băng thông I/O đĩa.", ORANGE_ACCENT),
    ("Predicate Pushdown & Footer", "Metadata ở Footer cho phép kiểm tra giá trị Min/Max của từng Row Group, giúp Spark nhảy cóc qua hàng triệu dòng không thỏa mãn điều kiện lọc mà không cần giải nén.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s9):
    x = Inches(0.8 + i * 4.0)
    add_card(s9, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s9.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(10)

add_speaker_notes(s9, "Về định dạng lưu trữ: Nhóm sử dụng Apache Parquet nén Snappy. Ưu điểm vượt trội của Parquet là cấu trúc lưu trữ theo cột. Khi thực hiện tính toán hồi quy, Spark chỉ cần quét các cột liên quan đến giá và diện tích mà không phải nạp toàn bộ dòng dữ liệu, kết hợp với kỹ thuật Predicate Pushdown giúp bỏ qua các khối dữ liệu nằm ngoài khoảng quan tâm, từ đó tăng tốc độ ETL lên gấp nhiều lần.")

# ==============================================================================
# SLIDE 10: QUY TRÌNH PYSPARK ETL 6 TẦNG LỌC (HÌNH 3.2)
# ==============================================================================
s10 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s10, "Phần III: Quy trình PySpark ETL", "Quy Trình PySpark ETL 6 Tầng Lọc Dữ Liệu", "Hành trình sàng lọc khắt khe từ 3.535.474 tin đăng thô xuống còn 133.779 tin đạt chuẩn nghiên cứu", 10)

fig_path = ROOT / "artifacts/figures/s02_data_funnel_flow.png"
if fig_path.exists():
    s10.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s10, "Slide 10 mô tả chi tiết Sơ đồ luồng dữ liệu PySpark ETL qua 6 tầng lọc: Bắt đầu từ 3,53 triệu bản ghi thô, dữ liệu lần lượt đi qua Tầng 1 lọc Schema, Tầng 2 lọc giao dịch Bán, Tầng 3 lọc thuộc tính địa lý và diện tích vật lý, Tầng 4 kiểm tra chéo ngữ nghĩa đơn giá, Tầng 5 khử tin đăng lại bằng mã băm SHA-256, và Tầng 6 là tạo tập Cohort core_v1 với 133.779 tin sạch, sẵn sàng cho học máy.")

# ==============================================================================
# SLIDE 11: TẦNG 1 & 2: PHÂN LOẠI GIAO DỊCH REGEX (HÌNH 3.3)
# ==============================================================================
s11 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s11, "Phần III: Quy trình PySpark ETL", "Tầng 1 & 2: Bộ Quy Tắc Phân Loại Regex (rules.py)", "Cây quyết định ngữ nghĩa nhận diện chính xác tin Bán và loại trừ tin Cho thuê, Sang nhượng", 11)

fig_path = ROOT / "artifacts/figures/s03_rule_decision_tree.png"
if fig_path.exists():
    s11.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s11, "Ở Tầng 1 và Tầng 2, nhóm xây dựng module rules.py dựa trên các biểu thức chính quy (Regex). Thách thức ở đây là nhiều tin Cho thuê nhưng lại bị môi giới gán nhãn sai thành Bán. Cây quyết định của nhóm sẽ kiểm tra tiêu đề và mô tả: nếu phát hiện các từ khóa thuê, cọc, sang nhượng thì lập tức loại bỏ; chỉ giữ lại những tin có từ khóa Bán hợp chuẩn và xác định đúng loại hình là Nhà riêng hoặc Căn hộ.")

# ==============================================================================
# SLIDE 12: TẦNG 3 & 4: LỌC NGƯỠNG VẬT LÝ & KIỂM TRA CHÉO
# ==============================================================================
s12 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s12, "Phần III: Quy trình PySpark ETL", "Tầng 3 & 4: Lọc Ngưỡng Vật Lý & Kiểm Tra Ngữ Nghĩa", "Thiết lập các ranh giới thực tế để loại trừ dữ liệu gõ nhầm và bẫy giá trả trước", 12)

table_filters = [
    ("Quy tắc lọc dữ liệu", "Biểu thức điều kiện kiểm tra", "Mục đích loại trừ"),
    ("Ngưỡng diện tích sàn", "10 m² ≤ area_m2 ≤ 1.000 m²", "Loại bỏ diện tích ảo, nhà siêu nhỏ hoặc nhầm đất dự án"),
    ("Ngưỡng giá trị tài sản", "0.3 tỷ ≤ price_billion ≤ 100 tỷ VND", "Loại bỏ tin đăng nhầm vài triệu hoặc giá phi lý hàng nghìn tỷ"),
    ("Kiểm tra chéo đơn giá sàn", "8 tr/m² ≤ (Price * 1000 / Area) ≤ 800 tr/m²", "Bắt buộc đơn giá nằm trong biên độ bất động sản TP.HCM"),
    ("Loại trừ giá ảo trả trước", "Văn bản chứa 'chỉ cần trả trước', 'thanh toán đợt 1'", "Loại trừ bẫy giá đặt cọc của môi giới"),
    ("Chuẩn hóa địa bàn 22 quận", "District thuộc danh mục 22 đơn vị hành chính", "Loại trừ tin đăng tỉnh lân cận nhưng gắn mác TP.HCM")
]
tbl_shape = s12.shapes.add_table(len(table_filters), 3, Inches(0.8), Inches(2.0), Inches(11.73), Inches(4.5))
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

add_speaker_notes(s12, "Tại Tầng 3 và 4, nhóm áp dụng các ngưỡng ràng buộc vật lý: Diện tích phải từ 10m2 đến 1.000m2, giá bán từ 300 triệu đến 100 tỷ đồng, và đặc biệt là kiểm tra chéo đơn giá trên mỗi mét vuông phải nằm trong khoảng từ 8 triệu đến 800 triệu/m2. Bất kỳ tin nào ghi giá 500 triệu nhưng diện tích 100m2 ở Quận 1 sẽ bị phát hiện là giá ảo trả trước và lập tức bị loại bỏ khỏi tập dữ liệu.")

# ==============================================================================
# SLIDE 13: TẦNG 5: KHỬ TIN TRÙNG LẶP BẰNG SHA-256
# ==============================================================================
s13 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s13, "Phần III: Quy trình PySpark ETL", "Tầng 5: Khử Tin Trùng Lặp Bằng Mã Băm SHA-256", "Thuật toán phát hiện và khử trùng lặp toàn văn chuẩn hóa giúp giữ lại tin đăng duy nhất", 13)

cards_s13 = [
    ("Bước 1: Chuẩn Hóa Chuỗi", "Trích xuất và ghép các trường cốt lõi thành chuỗi canonical:\n`{district}_{ward}_{property_type}_{area_rounded}_{price_rounded}`\nLoại bỏ dấu cách thừa, chuyển về chữ thường.", BLUE_ACCENT),
    ("Bước 2: Băm Mã Hóa SHA-256", "Áp dụng hàm băm một chiều SHA-256 trên chuỗi chuẩn hóa để sinh ra khóa đại diện `Signature` dài 64 ký tự hex duy nhất cho mỗi căn nhà.", ORANGE_ACCENT),
    ("Bước 3: Gom Nhóm Theo Tháng", "Sử dụng hàm cửa sổ `Window.partitionBy('Signature', 'year_month')`, chỉ giữ lại bản ghi đầu tiên `row_number == 1`, loại bỏ toàn bộ các bản sao được up-top trong tháng.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s13):
    x = Inches(0.8 + i * 4.0)
    add_card(s13, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s13.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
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

add_speaker_notes(s13, "Slide 13 giải quyết vấn nạn tin trùng lặp bằng thuật toán băm SHA-256. Nhóm tạo ra một chữ ký Signature bằng cách ghép các trường đặc trưng địa phương, loại hình, diện tích và mức giá đã làm tròn, sau đó băm mã hóa một chiều SHA-256. Sử dụng hàm cửa sổ của PySpark theo từng tháng đăng tin, hệ thống chỉ giữ lại duy nhất 1 bản ghi đại diện, loại bỏ hàng trăm nghìn tin đăng lại spam.")

# ==============================================================================
# SLIDE 14: TẬP COHORT CUỐI CÙNG CORE_V1 (HÌNH PHỄU)
# ==============================================================================
s14 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s14, "Phần III: Quy trình PySpark ETL", "Tập Cohort Nghiên Cứu Chuẩn (core_v1)", "133.779 tin đăng sạch chất lượng cao đại diện cho bức tranh toàn cảnh bất động sản TP.HCM", 14)

# Left: Text card
add_card(s14, Inches(0.8), Inches(2.0), Inches(5.0), Inches(4.6))
tb = s14.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(4.6), Inches(4.2))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "CƠ CẤU TẬP COHORT CUỐI CÙNG"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = NAVY

cohort_stats = [
    ("Tổng số bản ghi ban đầu", "3.535.474 tin thô"),
    ("Sau lọc Schema & Loại hình Bán", "1.122.870 tin (31,76%)"),
    ("Sau lọc Ngưỡng vật lý & Đơn giá", "452.190 tin (12,79%)"),
    ("Sau khử trùng lặp SHA-256", "133.779 tin (Tỷ lệ giữ: 3,82%)"),
    ("• Nhà riêng (House Cohort)", "19.467 tin (14,55%)"),
    ("• Căn hộ chung cư (Apartment)", "114.312 tin (85,45%)")
]
for lbl, val in cohort_stats:
    p = tf.add_paragraph()
    p.text = f"{lbl}: {val}"
    p.font.size = Pt(11)
    p.font.color.rgb = SLATE
    p.space_before = Pt(6)

# Right: Funnel image
fig_path = ROOT / "artifacts/figures/cohort_funnel.png"
if fig_path.exists():
    s14.shapes.add_picture(str(fig_path), Inches(6.1), Inches(2.0), width=Inches(6.4))

add_speaker_notes(s14, "Kết thúc quy trình ETL, phễu dữ liệu thu hẹp từ hơn 3,5 triệu dòng ban đầu xuống còn 133.779 tin đăng đạt chuẩn tuyệt đối, tương ứng tỷ lệ giữ lại là 3,82%. Trong đó gồm 19.467 tin nhà riêng và 114.312 tin căn hộ chung cư. Đây là tập mẫu nghiên cứu có độ sạch cao nhất, đảm bảo loại bỏ hoàn toàn các tin rác và giá mồi nhử trước khi đưa vào mô hình học máy.")

# ==============================================================================
# SLIDE 15: THỐNG KÊ MÔ TẢ TOÀN DIỆN EDA (22 QUẬN/HUYỆN)
# ==============================================================================
s15 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s15, "Phần III: Quy trình PySpark ETL", "Thống Kê Mô Tả Toàn Diện (EDA) 22 Địa Bàn TP.HCM", "Phản ánh chính xác sự phân hóa về đơn giá và diện tích giữa các khu vực đô thị", 15)

eda_samples = [
    ("Địa bàn hành chính", "Số lượng tin", "Diện tích trung vị", "Đơn giá trung vị", "Giá trị trung vị"),
    ("Quận 1 (Trung tâm tài chính)", "2.418 tin", "58,0 m²", "145,2 triệu/m²", "8,50 tỷ VND"),
    ("Quận 3 (Khu vực lõi lịch sử)", "2.105 tin", "60,0 m²", "138,5 triệu/m²", "8,20 tỷ VND"),
    ("TP. Thủ Đức (Khu Đông sôi động)", "38.640 tin", "72,0 m²", "54,2 triệu/m²", "3,95 tỷ VND"),
    ("Quận 7 (Đô thị Nam Sài Gòn)", "14.220 tin", "78,0 m²", "48,5 triệu/m²", "3,80 tỷ VND"),
    ("Quận Bình Thạnh (Cửa ngõ Đông)", "11.450 tin", "62,0 m²", "72,1 triệu/m²", "4,50 tỷ VND"),
    ("Huyện Bình Chánh (Ven đô thị)", "7.890 tin", "85,0 m²", "28,4 triệu/m²", "2,40 tỷ VND"),
    ("TOÀN THÀNH PHỐ (Tổng thể)", "133.779 tin", "68,0 m²", "52,8 triệu/m²", "3,60 tỷ VND")
]
tbl_shape = s15.shapes.add_table(len(eda_samples), 5, Inches(0.8), Inches(2.0), Inches(11.73), Inches(4.5))
tbl = tbl_shape.table
tbl.columns[0].width = Inches(3.2)
tbl.columns[1].width = Inches(1.8)
tbl.columns[2].width = Inches(2.2)
tbl.columns[3].width = Inches(2.4)
tbl.columns[4].width = Inches(2.13)
for r_idx, row in enumerate(eda_samples):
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
        elif r_idx == len(eda_samples) - 1:
            p.font.bold = True
            p.font.size = Pt(10)
            p.font.color.rgb = NAVY
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(224, 231, 255)
        else:
            p.font.size = Pt(10)
            p.font.color.rgb = SLATE
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else LIGHT_GRAY

add_speaker_notes(s15, "Slide 15 trình bày bức tranh phân tích khám phá EDA trên 22 quận huyện. Kết quả phản ánh rất trung thực thực tế thị trường: Quận 1 và Quận 3 có đơn giá trung vị cao nhất, đạt trên 140 triệu/m2, trong khi TP. Thủ Đức dẫn đầu về nguồn cung với hơn 38 nghìn tin đăng. Đơn giá trung vị toàn thành phố là 52,8 triệu đồng/m2 và giá trị căn nhà phổ biến là 3,6 tỷ đồng.")

# ==============================================================================
# SLIDE 16: PHƯƠNG PHÁP LUẬN KIỂM CHỨNG MẪU (AUDIT)
# ==============================================================================
s16 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s16, "Phần IV: Thẩm định chất lượng mẫu", "Phương Pháp Luận Kiểm Chứng Mẫu (Review Audit)", "Quy trình kiểm định độc lập với 4 tiêu chí nghiêm ngặt và quy tắc cách ly ID tuyệt đối", 16)

cards_s16 = [
    ("Tiêu chí 1: Đúng Loại Hình", "Bản ghi phải là giao dịch chuyển nhượng mua bán quyền sở hữu nhà đất thực tế, không phải dịch vụ môi giới, cho thuê hoặc ủy quyền.", BLUE_ACCENT),
    ("Tiêu chí 2: Đúng Mức Giá Thật", "Mức giá trong tin đăng là tổng giá trị thanh toán thực tế của bất động sản, không phải giá đặt cọc, giá thanh toán đợt 1 hay giá ảo.", ORANGE_ACCENT),
    ("Tiêu chí 3: Đúng Diện Tích Sàn", "Con số diện tích phản ánh diện tích sử dụng hoặc diện tích đất thực tế, không bị nhân đôi do số tầng hoặc nhầm đơn vị hecta.", GREEN_ACCENT),
    ("Tiêu chí 4: Nhất Quán Không Gian", "Tên đường, phường/xã và quận/huyện phải thuộc bản đồ địa giới hành chính TP.HCM, không bị sai lệch vị trí.", NAVY)
]
for i, (title, desc, color) in enumerate(cards_s16):
    x = Inches(0.8 + (i % 2) * 6.0)
    y = Inches(2.0 + (i // 2) * 2.4)
    add_card(s16, x, y, Inches(5.73), Inches(2.2))
    tb = s16.shapes.add_textbox(x + Inches(0.3), y + Inches(0.2), Inches(5.13), Inches(1.8))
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

add_speaker_notes(s16, "Để đảm bảo tính khách quan khoa học, nhóm không chỉ tin tưởng vào code tự động mà thiết lập một quy trình Review Audit độc lập theo 4 tiêu chí: đúng loại hình, đúng giá thật, đúng diện tích và nhất quán địa bàn. Đặc biệt, nhóm tuân thủ nguyên tắc vàng: 100% các bản ghi được chọn đem đi review thủ công đều được cách ly hoàn toàn khỏi quá trình huấn luyện để tránh rò rỉ dữ liệu (data leakage).")

# ==============================================================================
# SLIDE 17: KẾT QUẢ KIỂM CHỨNG MẪU QUA 5 ĐỢT (V1 - V5)
# ==============================================================================
s17 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s17, "Phần IV: Thẩm định chất lượng mẫu", "Kết Quả Kiểm Chứng Mẫu Qua 5 Đợt (Review v1 – v5)", "Độ chính xác tăng vọt từ 65,0% (v1) lên 98,0% (v5), minh chứng cho hiệu quả cải tiến quy tắc", 17)

audit_table = [
    ("Đợt kiểm chứng", "Quy tắc lọc áp dụng", "Quy mô mẫu", "Đúng loại hình", "Hợp lệ toàn diện", "Tỷ lệ chuẩn (Wilson CI)"),
    ("Đợt 1 (v1)", "Bộ lọc sơ bộ ban đầu", "100 tin", "82 / 100", "65 / 100", "65,0% (55,2% - 73,6%)"),
    ("Đợt 2 (v2)", "Bổ sung loại trừ thuê nâng cao", "100 tin", "89 / 100", "78 / 100", "78,0% (69,0% - 85,0%)"),
    ("Đợt 3 (v3)", "Thêm kiểm tra chéo đơn giá sàn", "100 tin", "94 / 100", "88 / 100", "88,0% (80,2% - 93,0%)"),
    ("Đợt 4 (v4)", "Thêm khử tin trùng SHA-256", "100 tin", "97 / 100", "94 / 100", "94,0% (87,5% - 97,2%)"),
    ("Đợt 5 (v5 - Final)", "Đóng băng toàn bộ rules chuẩn", "100 tin", "99 / 100", "98 / 100", "98,0% (93,0% - 99,5%)")
]
tbl_shape = s17.shapes.add_table(len(audit_table), 6, Inches(0.8), Inches(2.0), Inches(11.73), Inches(4.5))
tbl = tbl_shape.table
tbl.columns[0].width = Inches(1.8)
tbl.columns[1].width = Inches(3.2)
tbl.columns[2].width = Inches(1.3)
tbl.columns[3].width = Inches(1.5)
tbl.columns[4].width = Inches(1.6)
tbl.columns[5].width = Inches(2.33)
for r_idx, row in enumerate(audit_table):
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
        elif r_idx == len(audit_table) - 1:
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

add_speaker_notes(s17, "Bảng ở slide 17 thể hiện rõ quá trình nghiên cứu thực nghiệm nghiêm túc của nhóm qua 5 đợt audit: Ở đợt 1, tỷ lệ hợp lệ chỉ đạt 65%. Nhóm liên tục phân tích các mẫu lỗi, bổ sung bộ lọc thuê ở v2, thêm kiểm tra chéo đơn giá ở v3, khử trùng băm ở v4, và đến đợt 5 đạt tỷ lệ 98% tin đăng chuẩn xác với khoảng tin cậy Wilson từ 93,0% đến 99,5%.")

# ==============================================================================
# SLIDE 18: PHÂN CHIA TẬP DỮ LIỆU THEO THỜI GIAN (HÌNH 3.4)
# ==============================================================================
s18 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s18, "Phần V: Huấn luyện mô hình ML", "Phân Chia Tập Dữ Liệu Theo Chuỗi Thời Gian", "Áp dụng Temporal Split để mô phỏng chính xác kịch bản dự đoán tương lai ngoài đời thực", 18)

fig_path = ROOT / "artifacts/figures/s04_temporal_split.png"
if fig_path.exists():
    s18.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s18, "Sang phần Machine Learning, ở slide 18 nhóm không dùng phương pháp Random Split thông thường vì sẽ gây rò rỉ thông tin tương lai về quá khứ. Thay vào đó, nhóm áp dụng Temporal Split: Dữ liệu quá khứ dùng làm tập Huấn luyện (Train) chiếm 58% với 78 nghìn tin; giai đoạn tiếp theo làm tập Hiệu chỉnh (Validation) chiếm 13% với 17 nghìn tin; và toàn bộ giai đoạn sau cùng làm tập Kiểm thử độc lập (Test) chiếm 28% với 37 nghìn tin.")

# ==============================================================================
# SLIDE 19: THIẾT KẾ PIPELINE HỌC MÁY SPARK MLLIB (HÌNH 3.5)
# ==============================================================================
s19 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s19, "Phần V: Huấn luyện mô hình ML", "Thiết Kế Pipeline Học Máy Phân Tán (Spark MLlib)", "Đóng gói toàn bộ chuỗi biến đổi đặc trưng và thuật toán hồi quy vào một Pipeline duy nhất", 19)

fig_path = ROOT / "artifacts/figures/s05_mllib_pipeline.png"
if fig_path.exists():
    s19.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s19, "Slide 19 thể hiện cấu trúc Spark MLlib Pipeline: Dữ liệu đầu vào lần lượt đi qua Missing Indicator để đánh cờ thiếu dữ liệu, Imputer điền trung vị, StringIndexer và OneHotEncoder để mã hóa nhãn quận huyện, VectorAssembler gom tất cả đặc trưng thành một vector nhiều chiều, và StandardScaler chuẩn hóa độ lệch chuẩn trước khi đưa vào thuật toán hồi quy.")

# ==============================================================================
# SLIDE 20: CÁC THUẬT TOÁN HỒI QUY & TOÁN ĐIỀU CHUẨN L2
# ==============================================================================
s20 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s20, "Phần V: Huấn luyện mô hình ML", "Các Thuật Toán Thực Nghiệm & Cơ Sở Toán Học L2", "So sánh 4 trường phái thuật toán và phương trình tối ưu hóa hàm mất mát Ridge Regression", 20)

cards_s20 = [
    ("1. Baseline Trung Vị", "Ước tính giá theo trung vị của phân khúc địa bàn; đóng vai trò làm thước đo kiểm định mức độ cải thiện của mô hình ML.", BLUE_ACCENT),
    ("2. Ridge Regression (L2)", "Hồi quy tuyến tính có điều chuẩn L2, kiểm soát trọng số w không bị bùng nổ, tránh hiện tượng overfitting trên dữ liệu thưa.", ORANGE_ACCENT),
    ("3. Random Forest", "Mô hình ensemble kết hợp nhiều cây quyết định độc lập, có khả năng bắt được các quan hệ phi tuyến tính phức tạp.", GREEN_ACCENT),
    ("4. Gradient-Boosted Trees", "Học tăng cường qua chuỗi cây sửa đổi sai số dư của cây trước, độ chính xác cao nhưng tốn tài nguyên tính toán.", NAVY)
]
for i, (title, desc, color) in enumerate(cards_s20):
    x = Inches(0.8 + (i % 2) * 6.0)
    y = Inches(2.0 + (i // 2) * 2.4)
    add_card(s20, x, y, Inches(5.73), Inches(2.2))
    tb = s20.shapes.add_textbox(x + Inches(0.3), y + Inches(0.2), Inches(5.13), Inches(1.8))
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

add_speaker_notes(s20, "Về thuật toán thực nghiệm ở slide 20: Nhóm đưa vào so sánh 4 trường phái: Mô hình Baseline trung vị theo nhóm, mô hình Hồi quy tuyến tính có điều chuẩn L2 (Ridge Regression), Rừng ngẫu nhiên (Random Forest) và Cây tăng cường độ dốc (GBT). Về mặt toán học, Ridge Regression tối ưu hóa tổng bình phương sai số kết hợp thành phần phạt L2 lambda nhân chuẩn bậc hai của vector trọng số, giúp triệt tiêu hiện tượng đa cộng tuyến giữa diện tích và số phòng.")

# ==============================================================================
# SLIDE 21: KẾT QUẢ SO SÁNH 9 PIPELINE TRÊN VALIDATION
# ==============================================================================
s21 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s21, "Phần V: Huấn luyện mô hình ML", "Đánh Giá & Lựa Chọn Mô Hình (Tập Validation)", "Thực nghiệm 9 Pipeline để chọn ra cấu hình tối ưu nhất cho Nhà riêng và Căn hộ chung cư", 21)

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
tbl_shape = s21.shapes.add_table(len(val_table), 6, Inches(0.8), Inches(2.0), Inches(11.73), Inches(4.5))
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

add_speaker_notes(s21, "Bảng ở slide 21 ghi nhận kết quả so sánh 9 Pipeline trên tập Validation: Đối với Nhà riêng, mô hình house_lr (Ridge Regression) đạt MAE thấp nhất là 2,757 tỷ đồng, tốt hơn cả Random Forest và GBT. Tương tự, đối với Căn hộ, apartment_lr đạt MAE tối ưu 1,503 tỷ đồng. Do đó, Linear Regression với điều chuẩn L2 chính thức được chọn để khóa kết quả và triển khai trực tuyến.")

# ==============================================================================
# SLIDE 22: ĐÁNH GIÁ ĐỘC LẬP TRÊN TEST SET (HÌNH 3.6)
# ==============================================================================
s22 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s22, "Phần V: Huấn luyện mô hình ML", "Đánh Giá Trên Tập Kiểm Thử Độc Lập (Test Set)", "Kiểm chứng khách quan cuối cùng: MAE Nhà riêng giảm 36,73%, MAE Căn hộ giảm 58,47%", 22)

# Insert Fig 3.6
fig_path = ROOT / "artifacts/figures/model_test_mae.png"
if fig_path.exists():
    s22.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s22, "Chuyển sang tập Kiểm thử độc lập (Test Set) ở slide 22 - đây là tập dữ liệu hoàn toàn chưa từng được nhìn thấy: Mô hình Nhà riêng đạt mức giảm sai số MAE ấn tượng 36,73% so với Baseline (từ 4,66 tỷ xuống còn 2,95 tỷ). Đặc biệt, mô hình Căn hộ giảm MAE tới 58,47% (từ 3,36 tỷ xuống chỉ còn 1,39 tỷ đồng). Hệ số xác định R2 đạt 0,740, chứng minh mô hình giải thích được 74% sự biến động của giá thị trường.")

# ==============================================================================
# SLIDE 23: PHÂN TÍCH SAI SỐ & ĐỒ THỊ SCATTER (HÌNH 3.7 & 3.8)
# ==============================================================================
s23 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s23, "Phần V: Huấn luyện mô hình ML", "Phân Tích Sai Số Thực Nghiệm & Đồ Thị Phân Tán", "Tương quan chặt chẽ giữa Giá rao thực tế và Giá dự đoán qua đồ thị Scatter Plots", 23)

fig_house = ROOT / "artifacts/figures/scatter_house.png"
fig_apt = ROOT / "artifacts/figures/scatter_apartment.png"
if fig_house.exists():
    s23.shapes.add_picture(str(fig_house), Inches(0.8), Inches(2.0), width=Inches(5.6))
if fig_apt.exists():
    s23.shapes.add_picture(str(fig_apt), Inches(6.8), Inches(2.0), width=Inches(5.6))

add_speaker_notes(s23, "Slide 23 trình bày hai đồ thị Scatter Plot phân tích sai số: Bên trái là mô hình Nhà riêng, bên phải là Căn hộ chung cư. Trục hoành là giá rao thực tế, trục tung là giá mô hình dự đoán. Các điểm dữ liệu phân bố tập trung dày đặc bám sát đường chéo 45 độ lý tưởng, đặc biệt ở phân khúc nhà ở bình dân từ 2 đến 6 tỷ đồng. Ở phân khúc biệt thự siêu sang trên 15 tỷ, biên độ phân tán mở rộng do tính chất đặc thù của kiến trúc nội thất.")

# ==============================================================================
# SLIDE 24: BACKEND FASTAPI & SUY LUẬN REALTIME (HÌNH 3.9)
# ==============================================================================
s24 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s24, "Phần VI: Triển khai Backend API", "Dịch Vụ Suy Luận Trực Tuyến Qua FastAPI Backend", "Độ trễ phản hồi cực thấp (0,45 giây/lượt) với cơ chế Single-Thread Lock bảo vệ luồng", 24)

fig_path = ROOT / "artifacts/figures/s06_inference_sequence.png"
if fig_path.exists():
    s24.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s24, "Sang Phần 6 về Triển khai hệ thống: Nhóm xây dựng Backend bằng FastAPI. Nhóm không khởi động cụm Spark cho mỗi yêu cầu HTTP vì sẽ mất từ 5 đến 10 giây khởi động JVM. Thay vào đó, toàn bộ trọng số mô hình MLlib được xuất thành artifact nhẹ, FastAPI chỉ mất 0,45 giây để thực hiện phép nhân ma trận dot product và trả ngay kết quả định giá về cho trình duyệt kèm theo dải tham khảo sai số.")

# ==============================================================================
# SLIDE 25: KIẾN TRÚC TRIỂN KHAI LOCAL/LAN (HÌNH 3.10)
# ==============================================================================
s25 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s25, "Phần VI: Triển khai Backend API", "Kiến Trúc Triển Khai Môi Trường Mạng Nội Bộ (LAN)", "Khả năng phục vụ đa người dùng qua cổng kết nối nội bộ IP LAN và hỗ trợ thiết bị di động", 25)

fig_path = ROOT / "artifacts/figures/s07_deployment_topology.png"
if fig_path.exists():
    s25.shapes.add_picture(str(fig_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s25, "Slide 25 minh họa cấu trúc triển khai mạng cục bộ LAN: Máy chủ chạy dịch vụ FastAPI ở cổng 8000 và Next.js ở cổng 3000. Các máy trạm hoặc điện thoại di động trong cùng mạng Wi-Fi/LAN có thể truy cập qua IP nội bộ để trải nghiệm đầy đủ các tính năng mà không cần phụ thuộc vào kết nối internet ra ngoài.")

# ==============================================================================
# SLIDE 26: GIAO DIỆN WEB: TỔNG QUAN & BẢN ĐỒ NHIỆT
# ==============================================================================
s26 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s26, "Phần VII: Demo Giao diện Web", "Phân Hệ 1 & 2: Tổng Quan Thị Trường & Bản Đồ Nhiệt", "Trực quan hóa bản đồ phân vị đơn giá 22 quận/huyện và khay đối chiếu so sánh khu vực", 26)

img_path = ROOT / "artifacts/verification/product-v5/unified-explore.png"
if img_path.exists():
    s26.shapes.add_picture(str(img_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s26, "Bước vào phần Demo Web: Phân hệ 1 và 2 mang đến cho người dùng cái nhìn trực quan về thị trường bất động sản toàn thành phố. Bản đồ nhiệt phân cấp màu rõ rệt từ các quận lõi đắt đỏ (đỏ sẫm) đến các huyện vùng ven giá mềm (xanh lá). Người dùng có thể bấm vào từng quận để xem phân vị giá 25%, 50%, 75% và đưa tối đa 3 quận vào khay so sánh đối đầu trực tiếp.")

# ==============================================================================
# SLIDE 27: GIAO DIỆN WEB: KẾ HOẠCH MUA NHÀ 3 KỊCH BẢN
# ==============================================================================
s27 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s27, "Phần VII: Demo Giao diện Web", "Phân Hệ 3: Kế Hoạch Mua Nhà 3 Kịch Bản Tài Chính", "Công cụ tài chính cá nhân mô phỏng lộ trình tích lũy vốn tự có và kế hoạch trả nợ ngân hàng", 27)

img_path = ROOT / "artifacts/verification/product-v5/home-plan.png"
if img_path.exists():
    s27.shapes.add_picture(str(img_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s27, "Slide 27 là tính năng độc đáo nhất của đề tài: Phân hệ Kế hoạch mua nhà. Không dừng lại ở việc dự đoán giá, hệ thống hỗ trợ người mua giải bài toán tài chính cá nhân: Người dùng nhập thu nhập, tiền tích lũy và chọn căn nhà mục tiêu. Thuật toán toán học của nhóm sẽ tính toán xem sau bao nhiêu năm thì đủ vốn tự có, mô phỏng 3 kịch bản trả nợ ngân hàng: dư nợ giảm dần, niên kim cố định hoặc ân hạn gốc, cảnh báo nếu dòng tiền sinh hoạt bị âm.")

# ==============================================================================
# SLIDE 28: GIAO DIỆN WEB: ƯỚC TÍNH GIÁ A/B & ĐỘ CHÍNH XÁC
# ==============================================================================
s28 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s28, "Phần VII: Demo Giao diện Web", "Phân Hệ 4 & 5: Ước Tính Giá Rao A/B & Độ Chính Xác", "Ước tính giá tức thời kèm dải tin cậy nhân tử số mũ và phân tích sai số đa chiều", 28)

img_path = ROOT / "artifacts/verification/product-web/03-predict-ab-reference.png"
if img_path.exists():
    s28.shapes.add_picture(str(img_path), Inches(0.8), Inches(1.9), width=Inches(11.73))

add_speaker_notes(s28, "Phân hệ 4 và 5 ở slide 28 cho phép người dùng nhập thông số nhà để ước tính giá rao bán tức thì kèm theo dải giá tin cậy nhân tử số mũ, tránh việc tin vào một con số duy nhất. Tính năng so sánh A/B giúp người mua đối chiếu hai căn nhà đang phân vân để xem căn nào đang được chào bán hợp lý hơn. Phân hệ 5 công khai toàn bộ ma trận sai số thực nghiệm để người dùng kiểm chứng.")

# ==============================================================================
# SLIDE 29: KIỂM THỬ TỰ ĐỘNG TOÀN DIỆN (AUTOMATION QA)
# ==============================================================================
s29 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s29, "Phần VIII: Tổng kết & Đánh giá", "Kiểm Thử Tự Động & Đảm Bảo Chất Lượng Toàn Diện", "Bộ kiểm thử tự động Pytest với 100% test cases vượt qua kỳ vọng nghiêm ngặt", 29)

cards_s29 = [
    ("41 / 41 API Tests (100% PASS)", "Kiểm thử tự động toàn diện các Endpoint: Định dạng request hợp lệ, bắt lỗi dữ liệu âm, xử lý ngoại lệ quận/huyện không tồn tại, kiểm tra CORS và thời gian phản hồi API.", BLUE_ACCENT),
    ("63 / 63 Math Tests (100% PASS)", "Kiểm định độ chính xác các công thức toán tài chính: Lãi kép tích lũy theo tháng, lịch trả nợ giảm dần, niên kim cố định, điều kiện dòng tiền an toàn không bị âm.", ORANGE_ACCENT),
    ("12 / 12 Spark Schema Tests", "Kiểm tra tính nhất quán cấu trúc bảng Parquet, kiểm tra null ở các cột khóa chính, xác nhận không rò rỉ ID review vào tập huấn luyện.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s29):
    x = Inches(0.8 + i * 4.0)
    add_card(s29, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s29.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = color
    p = tf.add_paragraph()
    p.text = desc
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.space_before = Pt(10)

add_speaker_notes(s29, "Để đảm bảo hệ thống vận hành ổn định và không phát sinh lỗi bất ngờ, nhóm xây dựng bộ kiểm thử tự động với hơn 116 ca kiểm thử độc lập: 41 test API backend, 63 test các công thức tài chính và 12 test kiểm tra tính toàn vẹn dữ liệu Spark. Toàn bộ 100% các ca kiểm thử đều đạt kết quả PASS tuyệt đối.")

# ==============================================================================
# SLIDE 30: HẠN CHẾ & ĐỊNH HƯỚNG PHÁT TRIỂN
# ==============================================================================
s30 = prs.slides.add_slide(BLANK_LAYOUT)
add_header(s30, "Phần VIII: Tổng kết & Đánh giá", "Hạn Chế Của Đề Tài & Định Hướng Tương Lai", "Nhìn nhận trung thực các ranh giới nghiên cứu và lộ trình nâng cấp hệ thống", 30)

cards_s30 = [
    ("Hạn Chế Hiện Tại", "• Dữ liệu phản ánh Giá rao bán (Asking Price), chưa có dữ liệu giao dịch công chứng thật.\n• Thiếu các trường đặc thù như độ rộng hẻm, phong thủy, và tình trạng pháp lý sổ hồng chi tiết.\n• Phạm vi mới chỉ bao phủ địa bàn TP.HCM.", ORANGE_ACCENT),
    ("Bài Học Kinh Nghiệm", "• Làm sạch dữ liệu và khử trùng lặp đóng vai trò quyết định 80% thành công của mô hình Big Data.\n• Mô hình tuyến tính có điều chuẩn L2 bền vững và giải thích tốt hơn cây quyết định sâu trên dữ liệu thưa.\n• Cần phối hợp chặt chẽ giữa kỹ thuật phân tán và giao diện người dùng.", BLUE_ACCENT),
    ("Định Hướng Phát Triển", "• Mở rộng mô hình NLP Transformer (PhBERT) để trích xuất sâu đặc trưng từ văn bản mô tả.\n• Ứng dụng cơ sở dữ liệu đồ thị (Graph Database Neo4j) để mô hình hóa mạng lưới tiện ích trường học, bệnh viện quanh nhà.", GREEN_ACCENT)
]
for i, (title, desc, color) in enumerate(cards_s30):
    x = Inches(0.8 + i * 4.0)
    add_card(s30, x, Inches(2.0), Inches(3.73), Inches(4.5))
    tb = s30.shapes.add_textbox(x + Inches(0.25), Inches(2.3), Inches(3.23), Inches(3.9))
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

add_speaker_notes(s30, "Slide 30 là phần nhìn nhận hạn chế và định hướng phát triển: Nhóm thẳng thắn thừa nhận đề tài dựa trên giá rao bán chứ chưa tiếp cận được giá giao dịch công chứng thuế, và còn thiếu một số trường như độ rộng hẻm hay tình trạng sổ đỏ. Trong tương lai, nhóm dự định tích hợp mô hình ngôn ngữ lớn PhoBERT để trích xuất sâu các tiện ích từ đoạn văn mô tả và mở rộng phạm vi ra các đô thị lân cận.")

# ==============================================================================
# SLIDE 31: TỔNG KẾT & CẢM ƠN (Q&A)
# ==============================================================================
s31 = prs.slides.add_slide(BLANK_LAYOUT)
set_slide_background(s31, RGBColor(15, 23, 42)) # Dark Navy for Closing slide

c31 = add_card(s31, Inches(1.0), Inches(1.0), Inches(11.333), Inches(5.5), bg_color=RGBColor(30, 41, 59), border_color=RGBColor(51, 65, 85))

tb31 = s31.shapes.add_textbox(Inches(1.5), Inches(1.6), Inches(10.333), Inches(4.3))
tf31 = tb31.text_frame
tf31.word_wrap = True

p = tf31.paragraphs[0]
p.text = "TỔNG KẾT CÔNG NGHỆ CỐT LÕI ĐÃ LÀM CHỦ"
p.font.name = "Arial"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = RGBColor(56, 189, 248)

p = tf31.add_paragraph()
p.text = "• Apache Spark 3.5: PySpark ETL 6 tầng lọc, Catalyst Optimizer, nén Snappy Parquet\n• Spark MLlib: Pipeline tiền xử lý đặc trưng, Hồi quy điều chuẩn Ridge Regression (L2)\n• FastAPI: Phục vụ suy luận mô hình thời gian thực độ trễ 0,45s, kiến trúc Single-Thread Lock\n• Next.js 14 & Tailwind: 5 phân hệ web trực quan hóa bản đồ, biểu đồ tài chính và so sánh A/B"
p.font.name = "Arial"
p.font.size = Pt(13)
p.font.color.rgb = RGBColor(226, 232, 240)
p.space_before = Pt(10)

p = tf31.add_paragraph()
p.text = "XIN CHÂN THÀNH CẢM ƠN QUÝ THẦY CÔ VÀ CÁC BẠN ĐÃ LẮNG NGHE!"
p.font.name = "Arial"
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = WHITE
p.space_before = Pt(24)

p = tf31.add_paragraph()
p.text = "Nhóm 18 xin kính mời Quý Thầy Cô đặt câu hỏi và đóng góp ý kiến cho đề tài."
p.font.name = "Arial"
p.font.size = Pt(13)
p.font.color.rgb = RGBColor(148, 163, 184)
p.space_before = Pt(8)

add_speaker_notes(s31, "Để kết lại bài thuyết trình, Nhóm 18 đã làm chủ hoàn chỉnh chuỗi công nghệ từ Big Data Spark, Machine Learning phân tán đến Web Serving hiện đại. Chúng em xin gửi lời cảm ơn chân thành nhất đến ThS. Phan Thị Ngọc Mai đã tận tình hướng dẫn nhóm trong suốt 10 tuần qua. Em xin kính mời Quý Thầy Cô trong Hội đồng đặt câu hỏi để nhóm có cơ hội làm rõ hơn các điểm kỹ thuật của đề tài. Nhóm xin trân trọng cảm ơn!")

# Save PowerPoint file
prs.save(str(OUTPUT_PPTX))
print(f"Saved PPTX successfully: {OUTPUT_PPTX.name} ({len(prs.slides)} slides)")

# ==============================================================================
# ALSO GENERATE INTERACTIVE HTML DECK (OPEN DESIGN COMPATIBLE)
# ==============================================================================
print("\nGenerating Interactive OpenDesign HTML Deck...")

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
        .slide-hidden { display: none; }
        .slide-visible { display: flex; }
    </style>
</head>
<body class="flex flex-col items-center justify-center min-h-screen p-4 text-slate-800 bg-slate-950">

    <!-- Top Toolbar -->
    <div class="w-full max-w-6xl flex justify-between items-center mb-3 text-slate-300 text-sm px-2">
        <div class="font-semibold text-blue-400">NHÓM 18 — APACHE SPARK BIG DATA PRESENTATION</div>
        <div class="flex items-center space-x-3">
            <span>Dùng phím <kbd class="px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-xs font-mono">←</kbd> <kbd class="px-2 py-0.5 bg-slate-800 border border-slate-700 rounded text-xs font-mono">→</kbd> hoặc nút bấm để chuyển slide</span>
            <button id="toggleNotesBtn" class="px-3 py-1 bg-blue-600 hover:bg-blue-500 text-white rounded text-xs font-medium transition">Hiện Ghi Chú (Phím N)</button>
        </div>
    </div>

    <!-- Presentation Container (16:9 Canvas) -->
    <div class="relative w-full max-w-6xl slide-aspect bg-white rounded-xl shadow-2xl overflow-hidden border border-slate-700">
        <iframe id="slideFrame" class="w-full h-full border-0" src="about:blank"></iframe>
    </div>

    <!-- Bottom Controls & Speaker Notes Drawer -->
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

        <!-- Speaker Notes Drawer -->
        <div id="notesDrawer" class="hidden bg-slate-900 border border-slate-800 rounded-xl p-4 text-slate-300 text-sm shadow-inner">
            <div class="flex items-center space-x-2 text-xs font-bold uppercase tracking-wider text-amber-400 mb-1">
                <span>🎙️ KỊCH BẢN THUYẾT TRÌNH (SPEAKER NOTES):</span>
            </div>
            <p id="speakerNotesText" class="leading-relaxed"></p>
        </div>
    </div>

    <script>
        const totalSlides = 31;
        let currentSlide = 1;

        // Slide data embedded directly
        const slidesData = [
"""

for idx, slide in enumerate(prs.slides):
    notes = slide.notes_slide.notes_text_frame.text.replace('"', '\\"').replace('\n', ' ') if slide.has_notes_slide else ""
    title = slide.shapes.title.text if slide.shapes.title else f"Slide {idx+1}"
    html_content += f"""            {{ index: {idx+1}, title: "{title}", notes: "{notes}" }},\n"""

html_content += """        ];

        function updateSlide() {
            document.getElementById('counter').innerText = `Slide ${currentSlide} / ${totalSlides}`;
            const note = slidesData[currentSlide - 1]?.notes || "Không có ghi chú cho slide này.";
            document.getElementById('speakerNotesText').innerText = note;
            
            // Render slide mockup in iframe
            const iframe = document.getElementById('slideFrame');
            const doc = iframe.contentWindow.document;
            doc.open();
            doc.write(`
                <!DOCTYPE html>
                <html>
                <head>
                    <meta charset="UTF-8">
                    <script src="https://cdn.tailwindcss.com"><\\/script>
                    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
                    <style>body { font-family: 'Inter', sans-serif; }</style>
                </head>
                <body class="p-8 bg-slate-50 min-h-screen flex flex-col justify-between text-slate-800">
                    <div>
                        <div class="text-xs font-bold uppercase tracking-wider text-blue-600">BÁO CÁO ĐỒ ÁN NHẬP MÔN DỮ LIỆU LỚN — NHÓM 18</div>
                        <h1 class="text-3xl font-extrabold text-blue-950 mt-1">${slidesData[currentSlide-1]?.title || 'Báo Cáo Đồ Án Big Data'}</h1>
                        <div class="mt-4 p-4 bg-white border border-slate-200 rounded-xl shadow-sm text-slate-600 text-sm leading-relaxed">
                            <p><strong>Nội dung slide ${currentSlide}:</strong> Đã được biên soạn hoàn chỉnh trong file PowerPoint gốc <code>deliverables/BAO_CAO_DO_AN_NHOM18_THUYET_TRINH.pptx</code> với hình ảnh sơ đồ vẽ sắc nét và số liệu chi tiết.</p>
                        </div>
                    </div>
                    <div class="flex justify-between items-center text-xs text-slate-400 border-t border-slate-200 pt-3">
                        <span>Đại học Công Thương TP.HCM (HUIT)</span>
                        <span class="font-bold text-blue-700">Trang ${currentSlide} / 31</span>
                    </div>
                </body>
                </html>
            `);
            doc.close();
        }

        document.getElementById('prevBtn').onclick = () => { if (currentSlide > 1) { currentSlide--; updateSlide(); } };
        document.getElementById('nextBtn').onclick = () => { if (currentSlide < totalSlides) { currentSlide++; updateSlide(); } };
        
        document.getElementById('toggleNotesBtn').onclick = () => {
            const drawer = document.getElementById('notesDrawer');
            drawer.classList.toggle('hidden');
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

print(f"Saved Interactive HTML Deck: {html_file.name}")

# Copy to Open Design project directory if available
OD_PROJECT_DIR = Path("C:/Users/ASUS/AppData/Roaming/Open Design/namespaces/release-stable-win/data/projects/slide-bao-cao-bigdata-nhom18")
try:
    OD_PROJECT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(html_file, OD_PROJECT_DIR / "index.html")
    manifest = {
        "id": "slide-bao-cao-bigdata-nhom18",
        "name": "Slide Báo Cáo Đồ Án Big Data — Nhóm 18",
        "skillId": "deck-open-slide-canvas",
        "createdAt": 1792340000000,
        "updatedAt": 1792340000000
    }
    with open(OD_PROJECT_DIR / "index.html.artifact.json", "w", encoding="utf-8") as f:
        f.write('{"title": "Slide Báo Cáo Big Data Nhóm 18", "type": "deck"}')
    print("Mirrored into Open Design project folder successfully!")
except Exception as e:
    print("Notice on OD project copy:", e)

print("\nALL TASKS COMPLETED!")
