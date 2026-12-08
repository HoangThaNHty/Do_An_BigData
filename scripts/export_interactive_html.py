import sys
import os
import shutil
import json
from pathlib import Path
import pptx

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path("d:/slider/real-estate-bigdata").resolve()
PPTX_PATH = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18_THUYET_TRINH_CHUAN.pptx"
SLIDES_HTML_DIR = ROOT / "deliverables/slides"
SLIDES_FIG_DIR = SLIDES_HTML_DIR / "figures"
OD_PROJECT_DIR = Path("C:/Users/ASUS/AppData/Roaming/Open Design/namespaces/release-stable-win/data/projects/slide-bao-cao-bigdata-nhom18")
OD_FIG_DIR = OD_PROJECT_DIR / "figures"

SLIDES_FIG_DIR.mkdir(parents=True, exist_ok=True)
OD_FIG_DIR.mkdir(parents=True, exist_ok=True)

# Copy figures
FIG_SRC = ROOT / "artifacts/figures"
for f in FIG_SRC.glob("*.png"):
    shutil.copy2(f, SLIDES_FIG_DIR / f.name)
    shutil.copy2(f, OD_FIG_DIR / f.name)
print(f"Copied {len(list(FIG_SRC.glob('*.png')))} figures to HTML and OpenDesign folders.")

# Parse Presentation
prs = pptx.Presentation(str(PPTX_PATH))
slides_data = []

IMAGE_MAP = {
    13: ["s01_system_architecture.png"],
    17: ["s02_data_funnel_flow.png"],
    18: ["s03_rule_decision_tree.png"],
    22: ["s04_temporal_split.png"],
    23: ["s05_mllib_pipeline.png"],
    26: ["model_test_mae.png"],
    27: ["scatter_house.png", "scatter_apartment.png"]
}

for idx, slide in enumerate(prs.slides):
    slide_num = idx + 1
    notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
    
    # Extract text blocks
    text_blocks = []
    tables_data = []
    has_image = False
    
    for shp in slide.shapes:
        if shp.has_text_frame:
            txt = shp.text_frame.text.strip()
            if txt:
                paragraphs = [p.text.strip() for p in shp.text_frame.paragraphs if p.text.strip()]
                text_blocks.append(paragraphs)
        elif shp.has_table:
            tbl = shp.table
            rows_data = []
            for r in tbl.rows:
                row_vals = [c.text.strip() for c in r.cells]
                rows_data.append(row_vals)
            tables_data.append(rows_data)
        elif shp.shape_type == pptx.enum.shapes.MSO_SHAPE_TYPE.PICTURE:
            has_image = True

    # Identify Header elements
    category = "BÁO CÁO ĐỒ ÁN"
    title = f"Slide {slide_num}"
    subtitle = ""
    cards = []
    
    if slide_num == 1:
        category = "HUIT — ĐỒ ÁN NHẬP MÔN DỮ LIỆU LỚN"
        title = "PHÂN TÍCH DỮ LIỆU TIN ĐĂNG VÀ XÂY DỰNG HỆ THỐNG ƯỚC TÍNH GIÁ RAO BÁN NHÀ Ở TẠI TP. HỒ CHÍ MINH BẰNG APACHE SPARK"
        subtitle = "Báo Cáo Đồ Án Kết Thúc Học Phần — Lớp học phần: 14DHTH06 — Nhóm 18"
    elif slide_num == 31:
        category = "TỔNG KẾT ĐỒ ÁN"
        title = "XIN CHÂN THÀNH CẢM ƠN QUÝ THẦY CÔ VÀ CÁC BẠN!"
        subtitle = "Nhóm 18 xin trân trọng cảm ơn ThS. Phan Thị Ngọc Mai cùng Hội đồng thẩm định"
    else:
        # Standard header
        if len(text_blocks) >= 1 and len(text_blocks[0]) >= 1:
            category = text_blocks[0][0]
        if len(text_blocks) >= 2 and len(text_blocks[1]) >= 1:
            title = text_blocks[1][0]
        if len(text_blocks) >= 3 and len(text_blocks[2]) >= 1:
            if not text_blocks[2][0].startswith("Đồ Án Nhập Môn"):
                subtitle = text_blocks[2][0]

        # Extract cards (text blocks from shape index 4 onwards)
        # Typically cards have badge/number, title, desc
        card_blocks = [b for b in text_blocks[3:] if not any("Đồ Án Nhập Môn" in line for line in b)]
        for b in card_blocks:
            if len(b) >= 2:
                card_title = b[1] if len(b) >= 3 and len(b[0]) <= 8 else b[0]
                card_desc = "\n".join(b[2:]) if len(b) >= 3 and len(b[0]) <= 8 else "\n".join(b[1:])
                cards.append({
                    "badge": b[0] if len(b) >= 3 and len(b[0]) <= 8 else "",
                    "title": card_title,
                    "desc": card_desc
                })

    slide_dict = {
        "index": slide_num,
        "category": category,
        "title": title,
        "subtitle": subtitle,
        "notes": notes,
        "images": IMAGE_MAP.get(slide_num, []),
        "tables": tables_data,
        "cards": cards,
        "is_cover": (slide_num == 1),
        "is_final": (slide_num == 31)
    }
    slides_data.append(slide_dict)

print(f"Parsed {len(slides_data)} slides successfully.")

# HTML Template with rich UI
html_template = f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Báo Cáo Đồ Án Big Data — Nhóm 18 — 31 Slides Chuẩn Thuyết Trình</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
    <style>
        body {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: #090d16;
            color: #f8fafc;
        }}
        .code-font {{ font-family: 'JetBrains Mono', monospace; }}
        .slide-canvas {{
            aspect-ratio: 16 / 9;
            width: 100%;
            max-width: 1200px;
        }}
        /* Custom scrollbar for speaker notes */
        ::-webkit-scrollbar {{ width: 6px; height: 6px; }}
        ::-webkit-scrollbar-track {{ background: #0f172a; }}
        ::-webkit-scrollbar-thumb {{ background: #334155; border-radius: 4px; }}
        ::-webkit-scrollbar-thumb:hover {{ background: #475569; }}
    </style>
</head>
<body class="min-h-screen flex flex-col items-center justify-between p-3 sm:p-6 select-none">

    <!-- Top Bar -->
    <header class="w-full max-w-[1200px] flex items-center justify-between pb-3 border-b border-slate-800 text-xs sm:text-sm">
        <div class="flex items-center space-x-3">
            <span class="px-2.5 py-1 bg-blue-600/20 text-blue-400 font-bold rounded-md border border-blue-500/30">HUIT • BIG DATA</span>
            <span class="text-slate-400 hidden sm:inline">Nhóm 18: Nguyễn Hoàng Thành Tỷ & Lê Minh Hoài</span>
        </div>
        <div class="flex items-center space-x-3 text-slate-400">
            <span class="hidden md:inline">Phím tắt: <kbd class="px-1.5 py-0.5 bg-slate-800 border border-slate-700 rounded text-xs code-font">←</kbd> <kbd class="px-1.5 py-0.5 bg-slate-800 border border-slate-700 rounded text-xs code-font">→</kbd> chuyển slide | <kbd class="px-1.5 py-0.5 bg-slate-800 border border-slate-700 rounded text-xs code-font">N</kbd> bật ghi chú</span>
            <button id="notesToggleBtn" class="px-3 py-1 bg-indigo-600 hover:bg-indigo-500 text-white rounded font-medium transition flex items-center space-x-1.5 shadow">
                <span>🎙️</span>
                <span id="notesBtnLabel">Hiện Kịch Bản</span>
            </button>
        </div>
    </header>

    <!-- Main Slide Canvas -->
    <main class="w-full max-w-[1200px] my-4 flex justify-center">
        <div id="slideContainer" class="slide-canvas bg-white text-slate-800 rounded-2xl shadow-2xl p-6 sm:p-10 flex flex-col justify-between overflow-hidden border border-slate-700/60 relative">
            <!-- Dynamic Slide Content Inserted Here -->
        </div>
    </main>

    <!-- Bottom Controls & Speaker Notes Drawer -->
    <footer class="w-full max-w-[1200px] flex flex-col space-y-3 pt-2">
        <!-- Navigation Controls -->
        <div class="flex items-center justify-between">
            <button id="prevBtn" class="px-5 py-2.5 bg-slate-800 hover:bg-slate-700 text-slate-200 rounded-xl font-semibold transition flex items-center space-x-2 border border-slate-700">
                <span>◀ Slide Trước</span>
            </button>
            <div class="flex items-center space-x-2">
                <span id="slideIndicator" class="px-4 py-1.5 bg-slate-800 text-blue-400 font-bold rounded-lg border border-slate-700 text-sm code-font">1 / 31</span>
            </div>
            <button id="nextBtn" class="px-5 py-2.5 bg-blue-600 hover:bg-blue-500 text-white rounded-xl font-semibold transition flex items-center space-x-2 shadow-lg shadow-blue-600/30">
                <span>Slide Kế Tiếp ▶</span>
            </button>
        </div>

        <!-- Speaker Notes Box -->
        <div id="notesDrawer" class="w-full bg-slate-900/90 backdrop-blur border border-amber-500/30 rounded-xl p-4 text-slate-200 shadow-xl transition-all">
            <div class="flex items-center justify-between mb-1.5">
                <span class="text-xs font-bold uppercase tracking-wider text-amber-400 flex items-center space-x-2">
                    <span>🎙️ KỊCH BẢN THUYẾT TRÌNH (SPEAKER NOTES PHỤ TRỢ BẢO VỆ):</span>
                </span>
                <span class="text-xs text-slate-400">Đọc trực tiếp khi thuyết trình</span>
            </div>
            <p id="speakerNotesText" class="text-sm leading-relaxed text-slate-100 font-normal">
                Đang tải ghi chú...
            </p>
        </div>
    </footer>

    <!-- Slide Data Store -->
    <script>
        const SLIDES = {json.dumps(slides_data, ensure_ascii=False)};
        let currentIndex = 0;
        let showNotes = true;

        const container = document.getElementById('slideContainer');
        const slideIndicator = document.getElementById('slideIndicator');
        const notesText = document.getElementById('speakerNotesText');
        const notesDrawer = document.getElementById('notesDrawer');
        const notesBtnLabel = document.getElementById('notesBtnLabel');

        function renderSlide(idx) {{
            const s = SLIDES[idx];
            slideIndicator.innerText = `${{s.index}} / ${{SLIDES.length}}`;
            notesText.innerText = s.notes || "Không có kịch bản thuyết trình riêng cho trang này.";

            // Cover Slide
            if (s.is_cover) {{
                container.className = "slide-canvas bg-gradient-to-br from-slate-950 via-slate-900 to-blue-950 text-white rounded-2xl shadow-2xl p-8 sm:p-12 flex flex-col justify-between border border-blue-900/40 relative";
                container.innerHTML = `
                    <div class="flex items-center justify-between border-b border-slate-800 pb-4">
                        <div class="text-xs font-bold tracking-widest uppercase text-blue-400">BỘ CÔNG THƯƠNG — TRƯỜNG ĐẠI HỌC CÔNG THƯƠNG TP. HỒ CHÍ MINH (HUIT)</div>
                        <div class="text-xs font-semibold px-3 py-1 bg-blue-600/30 border border-blue-400/40 rounded-full text-blue-300">ĐỒ ÁN HỌC PHẦN</div>
                    </div>
                    <div class="my-auto py-6">
                        <span class="px-3 py-1 bg-amber-500/20 text-amber-300 border border-amber-500/30 text-xs font-bold rounded uppercase tracking-wider">NHẬP MÔN DỮ LIỆU LỚN (BIG DATA)</span>
                        <h1 class="text-2xl sm:text-3xl font-extrabold text-white mt-4 leading-tight tracking-tight max-w-4xl">
                            PHÂN TÍCH DỮ LIỆU TIN ĐĂNG VÀ XÂY DỰNG HỆ THỐNG ƯỚC TÍNH GIÁ RAO BÁN NHÀ Ở TẠI TP. HỒ CHÍ MINH BẰNG APACHE SPARK
                        </h1>
                        <p class="text-slate-400 text-sm mt-3 max-w-3xl leading-relaxed">
                            Xử lý phân tán 3,53 triệu tin đăng với Apache Spark, Parquet, Snappy, Pipeline MLlib và Serving thời gian thực qua FastAPI
                        </p>
                    </div>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-4 border-t border-slate-800 text-xs sm:text-sm">
                        <div class="bg-slate-900/60 p-3 rounded-lg border border-slate-800">
                            <span class="text-slate-400">Giảng viên hướng dẫn:</span>
                            <div class="font-bold text-white mt-0.5">ThS. Phan Thị Ngọc Mai</div>
                            <span class="text-slate-500 text-xs">Lớp học phần: 14DHTH06</span>
                        </div>
                        <div class="bg-slate-900/60 p-3 rounded-lg border border-slate-800">
                            <span class="text-slate-400">Sinh viên thực hiện (Nhóm 18):</span>
                            <div class="font-bold text-white mt-0.5">Nguyễn Hoàng Thành Tỷ & Lê Minh Hoài</div>
                            <span class="text-slate-500 text-xs">Chuyên ngành Khoa học máy tính / CNTT</span>
                        </div>
                    </div>
                `;
                return;
            }}

            // Final Slide
            if (s.is_final) {{
                container.className = "slide-canvas bg-gradient-to-br from-slate-950 via-slate-900 to-indigo-950 text-white rounded-2xl shadow-2xl p-8 sm:p-12 flex flex-col justify-between border border-indigo-900/40 relative";
                container.innerHTML = `
                    <div class="text-xs font-bold uppercase tracking-wider text-sky-400 border-b border-slate-800 pb-3">TỔNG KẾT BÁO CÁO ĐỒ ÁN MÔN HỌC</div>
                    <div class="my-auto text-center py-6">
                        <div class="w-16 h-16 mx-auto bg-blue-600/20 border border-blue-500/40 text-blue-400 rounded-full flex items-center justify-center text-2xl mb-4">🎓</div>
                        <h1 class="text-2xl sm:text-3xl font-extrabold text-white leading-tight">
                            XIN CHÂN THÀNH CẢM ƠN QUÝ THẦY CÔ VÀ CÁC BẠN!
                        </h1>
                        <p class="text-slate-300 text-sm max-w-2xl mx-auto mt-4 leading-relaxed">
                            Nhóm 18 xin gửi lời tri ân sâu sắc nhất đến ThS. Phan Thị Ngọc Mai đã tận tình hướng dẫn trong suốt quá trình thực hiện đồ án Big Data.
                        </p>
                        <div class="mt-6 inline-block px-5 py-2.5 bg-amber-500/20 border border-amber-500/40 text-amber-300 font-bold rounded-xl text-sm">
                            HỎI & ĐÁP (Q&A SESSION) — NHÓM 18 SẴN SÀNG TRẢ LỜI
                        </div>
                    </div>
                    <div class="text-center text-xs text-slate-500 border-t border-slate-800 pt-3">
                        Đại học Công Thương TP.HCM (HUIT) • Khoa Công nghệ Thông tin
                    </div>
                `;
                return;
            }}

            // Standard Theory Slide
            container.className = "slide-canvas bg-white text-slate-800 rounded-2xl shadow-2xl p-6 sm:p-8 flex flex-col justify-between overflow-hidden border border-slate-200 relative";
            
            let bodyContent = "";

            // Case 1: Image Diagram Slide
            if (s.images && s.images.length > 0) {{
                if (s.images.length === 1) {{
                    bodyContent = `
                        <div class="my-auto flex flex-col items-center justify-center bg-slate-50 p-3 rounded-xl border border-slate-200">
                            <img src="figures/${{s.images[0]}}" alt="${{s.title}}" class="max-h-[340px] sm:max-h-[360px] object-contain rounded-lg shadow-sm" />
                            <div class="text-xs text-slate-500 mt-2 font-medium">Sơ đồ lý thuyết trích xuất từ tài liệu học thuật đồ án</div>
                        </div>
                    `;
                }} else {{
                    bodyContent = `
                        <div class="my-auto grid grid-cols-2 gap-4 bg-slate-50 p-3 rounded-xl border border-slate-200">
                            <div class="flex flex-col items-center">
                                <img src="figures/${{s.images[0]}}" class="max-h-[330px] object-contain rounded shadow-sm" />
                                <span class="text-xs text-slate-600 font-semibold mt-1">Phân khúc Nhà riêng</span>
                            </div>
                            <div class="flex flex-col items-center">
                                <img src="figures/${{s.images[1]}}" class="max-h-[330px] object-contain rounded shadow-sm" />
                                <span class="text-xs text-slate-600 font-semibold mt-1">Phân khúc Căn hộ</span>
                            </div>
                        </div>
                    `;
                }}
            }}
            // Case 2: Table Slide
            else if (s.tables && s.tables.length > 0) {{
                const tbl = s.tables[0];
                let tableHtml = `<div class="my-auto overflow-x-auto rounded-xl border border-slate-200 shadow-sm"><table class="w-full text-left text-xs border-collapse">`;
                tbl.forEach((row, rIdx) => {{
                    if (rIdx === 0) {{
                        tableHtml += `<thead class="bg-blue-900 text-white font-bold"><tr>`;
                        row.forEach(cell => {{
                            tableHtml += `<th class="p-2.5 border-b border-blue-950">${{cell}}</th>`;
                        }});
                        tableHtml += `</tr></thead><tbody>`;
                    }} else {{
                        const bg = rIdx % 2 === 1 ? 'bg-white' : 'bg-slate-50';
                        tableHtml += `<tr class="${{bg}} hover:bg-blue-50/50 transition">`;
                        row.forEach((cell, cIdx) => {{
                            const isHighlight = cell.includes("CHỌN");
                            const cellClass = isHighlight ? "font-bold text-blue-700 bg-emerald-50" : (cIdx === 0 ? "font-semibold text-slate-900" : "text-slate-700");
                            tableHtml += `<td class="p-2.5 border-b border-slate-200 ${{cellClass}}">${{cell}}</td>`;
                        }});
                        tableHtml += `</tr>`;
                    }}
                }});
                tableHtml += `</tbody></table></div>`;
                bodyContent = tableHtml;
            }}
            // Case 3: Modular Cards Slide
            else if (s.cards && s.cards.length > 0) {{
                const cols = s.cards.length === 4 ? "grid-cols-2 sm:grid-cols-4" : (s.cards.length === 2 ? "grid-cols-1 sm:grid-cols-2" : "grid-cols-1 sm:grid-cols-3");
                bodyContent = `<div class="my-auto grid ${{cols}} gap-4">`;
                s.cards.forEach((c, cIdx) => {{
                    const badge = c.badge || `Mục 0${{cIdx + 1}}`;
                    bodyContent += `
                        <div class="bg-slate-50 hover:bg-blue-50/30 transition p-4 sm:p-5 rounded-xl border border-slate-200 flex flex-col justify-start">
                            <span class="text-xs font-bold text-blue-600 tracking-wider">${{badge}}</span>
                            <h3 class="text-base font-bold text-blue-950 mt-1 mb-2 leading-snug">${{c.title}}</h3>
                            <p class="text-xs sm:text-sm text-slate-600 leading-relaxed whitespace-pre-line">${{c.desc}}</p>
                        </div>
                    `;
                }});
                bodyContent += `</div>`;
            }}

            container.innerHTML = `
                <div>
                    <div class="text-xs font-bold uppercase tracking-wider text-blue-600">${{s.category}}</div>
                    <h2 class="text-xl sm:text-2xl font-extrabold text-blue-950 mt-1 leading-snug">${{s.title}}</h2>
                    ${{s.subtitle ? `<div class="text-slate-500 text-xs sm:text-sm mt-0.5">${{s.subtitle}}</div>` : ''}}
                </div>

                ${{bodyContent}}

                <div class="flex justify-between items-center text-xs text-slate-400 border-t border-slate-200 pt-2.5">
                    <span>Đại học Công Thương TP.HCM (HUIT) — Đồ Án Nhập Môn Dữ Liệu Lớn</span>
                    <span class="font-bold text-blue-700">Slide ${{s.index}} / ${{SLIDES.length}}</span>
                </div>
            `;
        }}

        function setSlide(idx) {{
            if (idx >= 0 && idx < SLIDES.length) {{
                currentIndex = idx;
                renderSlide(currentIndex);
            }}
        }}

        document.getElementById('prevBtn').onclick = () => setSlide(currentIndex - 1);
        document.getElementById('nextBtn').onclick = () => setSlide(currentIndex + 1);

        document.getElementById('notesToggleBtn').onclick = () => {{
            showNotes = !showNotes;
            notesDrawer.classList.toggle('hidden', !showNotes);
            notesBtnLabel.innerText = showNotes ? 'Ẩn Kịch Bản' : 'Hiện Kịch Bản';
        }};

        window.onkeydown = (e) => {{
            if (e.key === "ArrowLeft") setSlide(currentIndex - 1);
            else if (e.key === "ArrowRight" || e.key === " ") setSlide(currentIndex + 1);
            else if (e.key === "n" || e.key === "N") document.getElementById('notesToggleBtn').click();
        }};

        // Initial render
        renderSlide(0);
    </script>
</body>
</html>
"""

with open(SLIDES_HTML_DIR / "index.html", "w", encoding="utf-8") as f:
    f.write(html_template)
print("Saved interactive deck to:", SLIDES_HTML_DIR / "index.html")

# Open Design mirror
with open(OD_PROJECT_DIR / "index.html", "w", encoding="utf-8") as f:
    f.write(html_template)
with open(OD_PROJECT_DIR / "index.html.artifact.json", "w", encoding="utf-8") as f:
    f.write('{"title": "Slide Báo Cáo Big Data Nhóm 18 (31 Slides)", "type": "deck"}')
print("Mirrored to Open Design project:", OD_PROJECT_DIR)
