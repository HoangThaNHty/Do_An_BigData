"""Generate high-resolution architecture and workflow diagrams for Big Data report."""
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / 'artifacts/figures'
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['axes.edgecolor'] = '#D1D5DB'
plt.rcParams['axes.linewidth'] = 0.8

def draw_box(ax, x, y, w, h, title, subtitle="", bg="#F3F4F6", border="#4B5563", tc="#111827", title_size=10, sub_size=8, radius=0.02):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad={radius}",
                                fc=bg, ec=border, lw=1.2, zorder=2)
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w/2, y + h*0.62, title, ha="center", va="center", fontsize=title_size, fontweight="bold", color=tc, zorder=3)
        ax.text(x + w/2, y + h*0.28, subtitle, ha="center", va="center", fontsize=sub_size, color="#4B5563", zorder=3)
    else:
        ax.text(x + w/2, y + h/2, title, ha="center", va="center", fontsize=title_size, fontweight="bold", color=tc, zorder=3)

def draw_arrow(ax, x1, y1, x2, y2, label="", color="#4B5563"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="->", color=color, lw=1.5, shrinkA=3, shrinkB=3), zorder=4)
    if label:
        mx, my = (x1 + x2)/2, (y1 + y2)/2
        ax.text(mx, my + 0.02, label, ha="center", va="bottom", fontsize=8, color="#1F2937", fontweight="bold",
                bbox=dict(boxstyle="square,pad=0.2", fc="white", ec="none", alpha=0.8), zorder=5)

# --- S01: Sơ đồ kiến trúc tổng thể ---
def make_s01():
    fig, ax = plt.subplots(figsize=(12, 6.2), dpi=300)
    ax.set_xlim(0, 1.05)
    ax.set_ylim(0, 1.0)
    ax.axis("off")

    # Phase 1 Background
    bg_offline = patches.FancyBboxPatch((0.02, 0.51), 1.01, 0.46, boxstyle="round,pad=0.02", fc="#EFF6FF", ec="#93C5FD", lw=1.5)
    ax.add_patch(bg_offline)
    ax.text(0.04, 0.94, "PHA 1: XỬ LÝ DỮ LIỆU LỚN & HUẤN LUYỆN (OFFLINE - APACHE SPARK)", fontsize=11, fontweight="bold", color="#1E40AF")

    # Phase 2 Background
    bg_online = patches.FancyBboxPatch((0.02, 0.03), 1.01, 0.45, boxstyle="round,pad=0.02", fc="#F0FDF4", ec="#86EFAC", lw=1.5)
    ax.add_patch(bg_online)
    ax.text(0.04, 0.45, "PHA 2: PHỤC VỤ TRỰC TUYẾN & SUY LUẬN (ONLINE - FASTAPI + NEXT.JS)", fontsize=11, fontweight="bold", color="#166534")

    # 4 Columns in Phase 1 (w=0.19, gap=0.05)
    y1, h1 = 0.58, 0.30
    draw_box(ax, 0.04, y1, 0.19, h1, "10 Shards Parquet Nguồn", "3.500.744 dòng / 19 trường\noceanNG/vietnam-real-estates\nĐịnh dạng cột Snappy", bg="#DBEAFE", border="#2563EB", tc="#1E40AF")
    draw_box(ax, 0.28, y1, 0.19, h1, "PySpark SQL ETL Engine", "Lọc tin rao bán TP.HCM\nKiểm tra chéo giá/diện tích\nKhử trùng lặp toàn văn", bg="#FEF3C7", border="#D97706", tc="#92400E")
    draw_box(ax, 0.52, y1, 0.19, h1, "Tập Cohort core_v1", "133.779 tin nghiên cứu sạch\nTrain: 78k | Val: 17k | Test: 37k\nChia theo dòng thời gian", bg="#EDE9FE", border="#7C3AED", tc="#5B21B6")
    draw_box(ax, 0.76, y1, 0.19, h1, "Spark MLlib Pipeline", "Fit trên tập Train 6 tháng\nĐánh giá chọn model trên Val\nLR riêng nhà & riêng căn hộ", bg="#FCE7F3", border="#DB2777", tc="#9D174D")

    draw_arrow(ax, 0.23, y1 + h1/2, 0.28, y1 + h1/2, "Đọc cột")
    draw_arrow(ax, 0.47, y1 + h1/2, 0.52, y1 + h1/2, "Lọc sạch")
    draw_arrow(ax, 0.71, y1 + h1/2, 0.76, y1 + h1/2, "Train/Val/Test")

    # Phase 2 Components
    y2, h2 = 0.08, 0.32
    # Col 1: Next.js Client
    draw_box(ax, 0.04, y2, 0.19, h2, "Next.js 15 Web Client", "Cổng tương tác người dùng (:3000)\nBản đồ phân vị Leaflet 22 quận\nKế hoạch mua nhà 3 kịch bản\nSo sánh A/B & kiểm tra tin", bg="#E0E7FF", border="#4338CA", tc="#3730A3", title_size=9.5, sub_size=7.5)
    
    # Col 2: FastAPI Backend
    draw_box(ax, 0.28, y2, 0.19, h2, "FastAPI Inference Backend", "Dịch vụ API thời gian thực (:8000)\nResident Spark Session RAM\nKhóa đơn luồng chống xung đột\nVectorAssembler suy luận", bg="#DCFCE7", border="#16A34A", tc="#14532D", title_size=9.5, sub_size=7.5)

    # Col 3: Serving Table
    draw_box(ax, 0.52, y2, 0.19, h2, "Bảng Serving Parquet", "artifacts/market/serving\nThống kê gọn 22 quận TP.HCM\nPhân vị đơn giá p25, p50, p75\nKhông chứa chuỗi văn bản dài", bg="#FEF08A", border="#CA8A04", tc="#713F12", title_size=9.5, sub_size=7.5)

    # Col 4: Frozen Models
    draw_box(ax, 0.76, y2, 0.19, h2, "Artifacts Mô Hình ML", "artifacts/models/v1\nPipelineModel đã fit hoàn chỉnh\nhouse_lr (Nhà riêng)\napartment_lr (Căn hộ chung cư)", bg="#FBCFE8", border="#BE185D", tc="#831843", title_size=9.5, sub_size=7.5)

    # Vertical connections from Phase 1 to Phase 2
    draw_arrow(ax, 0.375, y1, 0.58, y2 + h2, "Xuất serving")
    draw_arrow(ax, 0.855, y1, 0.855, y2 + h2, "Lưu artifact")

    # Phase 2 horizontal connections
    draw_arrow(ax, 0.76, y2 + h2*0.65, 0.71, y2 + h2*0.65, "")
    draw_arrow(ax, 0.52, y2 + h2*0.65, 0.47, y2 + h2*0.65, "Nạp vào RAM")
    draw_arrow(ax, 0.23, y2 + h2*0.65, 0.28, y2 + h2*0.65, "HTTP REST")
    draw_arrow(ax, 0.28, y2 + h2*0.35, 0.23, y2 + h2*0.35, "JSON Result")

    plt.tight_layout()
    plt.savefig(FIG_DIR / "s01_system_architecture.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Generated s01_system_architecture.png")

# --- S02: Luồng dữ liệu qua các tầng lưu trữ ---
def make_s02():
    fig, ax = plt.subplots(figsize=(11, 4.5), dpi=300)
    ax.set_xlim(0, 1.1)
    ax.set_ylim(0, 1.0)
    ax.axis("off")

    stages = [
        ("Raw Data", "3.500.744 dòng\n10 shards Parquet", "#DBEAFE", "#2563EB"),
        ("TP.HCM Filter", "1.122.870 dòng\nNhà & Căn hộ", "#E0E7FF", "#4F46E5"),
        ("Dedup Level 1", "1.122.868 dòng\nBỏ 2 dòng trùng 100%", "#EDE9FE", "#7C3AED"),
        ("Quality Check", "149.975 ứng viên\n22k Nhà | 127k Căn hộ", "#FEF3C7", "#D97706"),
        ("Cohort core_v1", "133.779 tin sạch\nKhử tin đăng lại", "#DCFCE7", "#16A34A"),
    ]

    w, h, y = 0.16, 0.40, 0.35
    for i, (title, sub, bg, border) in enumerate(stages):
        x = 0.03 + i * 0.21
        draw_box(ax, x, y, w, h, title, sub, bg=bg, border=border)
        if i < len(stages) - 1:
            draw_arrow(ax, x + w, y + h/2, x + 0.21, y + h/2, "")

    ax.text(0.97, 0.88, "Train: 78.048 (58,3%)", fontsize=8.5, fontweight="bold", color="#1E40AF", bbox=dict(boxstyle="round", fc="#DBEAFE", ec="#3B82F6"))
    ax.text(0.97, 0.55, "Val: 17.886 (13,4%)", fontsize=8.5, fontweight="bold", color="#7C2D12", bbox=dict(boxstyle="round", fc="#FFEDD5", ec="#F97316"))
    ax.text(0.97, 0.22, "Test: 37.845 (28,3%)", fontsize=8.5, fontweight="bold", color="#065F46", bbox=dict(boxstyle="round", fc="#D1FAE5", ec="#10B981"))

    draw_arrow(ax, 0.03 + 4*0.21 + w, y + h*0.8, 0.96, 0.88, "")
    draw_arrow(ax, 0.03 + 4*0.21 + w, y + h*0.5, 0.96, 0.55, "")
    draw_arrow(ax, 0.03 + 4*0.21 + w, y + h*0.2, 0.96, 0.22, "")

    plt.tight_layout()
    plt.savefig(FIG_DIR / "s02_data_funnel_flow.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Generated s02_data_funnel_flow.png")

# --- S03: Cây quyết định phân loại tin đăng & kiểm tra chéo ---
def make_s03():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.0)
    ax.axis("off")

    draw_box(ax, 0.35, 0.85, 0.30, 0.12, "Tin đăng nguồn", "Tiêu đề + Mô tả + Giá + Diện tích", bg="#E0E7FF", border="#4338CA")

    draw_box(ax, 0.05, 0.65, 0.25, 0.12, "Tin Lưỡng tính", "Chứa cả từ BÁN & THUÊ", bg="#FEE2E2", border="#EF4444")
    draw_box(ax, 0.37, 0.65, 0.26, 0.12, "Tin Cho thuê", "cho thuê, giá thuê...", bg="#FEF3C7", border="#D97706")
    draw_box(ax, 0.70, 0.65, 0.25, 0.12, "Tin Rao bán", "cần bán, chính chủ bán...", bg="#DCFCE7", border="#16A34A")

    draw_arrow(ax, 0.40, 0.85, 0.18, 0.77, "Chứa cả 2")
    draw_arrow(ax, 0.50, 0.85, 0.50, 0.77, "Chỉ thuê")
    draw_arrow(ax, 0.60, 0.85, 0.82, 0.77, "Chỉ bán")

    draw_box(ax, 0.05, 0.45, 0.25, 0.10, "Cách ly (quarantine)", "Lý do: dual_transaction", bg="#FEE2E2", border="#DC2626", title_size=9)
    draw_box(ax, 0.37, 0.45, 0.26, 0.10, "Loại khỏi hồi quy bán", "Lý do: rental_listing", bg="#FEF3C7", border="#D97706", title_size=9)

    draw_arrow(ax, 0.18, 0.65, 0.18, 0.55)
    draw_arrow(ax, 0.50, 0.65, 0.50, 0.55)

    # Cross-validation from sale
    draw_box(ax, 0.65, 0.38, 0.32, 0.18, "Kiểm tra chéo đa trường (v4)", "• Giá khớp số tiền trong bài?\n• Không phải giá trả trước/đặt cọc?\n• Diện tích đất công nhận hợp lệ?\n• Đúng nhà ở (loại đất nền, CHDV)?", bg="#EFF6FF", border="#2563EB", title_size=9, sub_size=7.5)
    draw_arrow(ax, 0.82, 0.65, 0.82, 0.56)

    draw_box(ax, 0.50, 0.10, 0.25, 0.12, "Cách ly chất lượng", "Giá/diện tích mâu thuẫn", bg="#FEE2E2", border="#EF4444")
    draw_box(ax, 0.78, 0.10, 0.20, 0.12, "ỨNG VIÊN ĐẠT", "149.975 tin hợp lệ", bg="#DCFCE7", border="#16A34A")

    draw_arrow(ax, 0.73, 0.38, 0.63, 0.22, "Không đạt")
    draw_arrow(ax, 0.88, 0.38, 0.88, 0.22, "Đạt chuẩn")

    plt.tight_layout()
    plt.savefig(FIG_DIR / "s03_rule_decision_tree.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Generated s03_rule_decision_tree.png")

# --- S04: Trục thời gian phân chia dữ liệu ---
def make_s04():
    fig, ax = plt.subplots(figsize=(10, 3.5), dpi=300)
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.0)
    ax.axis("off")

    draw_box(ax, 0.05, 0.40, 0.55, 0.45, "TẬP HUẤN LUYỆN (TRAIN)", "06/2025 — 11/2025 (6 tháng)\n78.048 tin (12.192 nhà | 65.856 căn hộ)\nFit tiền xử lý: Imputer, OHE, StandardScaler\nHọc trọng số 9 Pipeline & Baseline", bg="#DBEAFE", border="#2563EB", title_size=11, sub_size=8.5)

    draw_box(ax, 0.62, 0.40, 0.15, 0.45, "VALIDATION", "12/2025 (1 tháng)\n17.886 tin\nChọn Model theo MAE\nTính bán kính dải q", bg="#FFEDD5", border="#EA580C", title_size=10, sub_size=8)

    draw_box(ax, 0.79, 0.40, 0.18, 0.45, "TẬP KIỂM THỬ (TEST)", "01/2026 — 03/2026 (3 tháng)\n37.845 tin\nĐÓNG BĂNG HOÀN TOÀN\nChỉ mở 1 lần duy nhất để đo MAE, RMSE, R², Coverage", bg="#D1FAE5", border="#059669", title_size=10, sub_size=8)

    ax.text(0.5, 0.15, "* Nguyên tắc phòng chống rò rỉ: 100% ID từng tham gia review AI (2.480 ID) bị loại bỏ khỏi cả 3 tập trên.", ha="center", va="center", fontsize=8.5, color="#4B5563", style="italic")

    plt.tight_layout()
    plt.savefig(FIG_DIR / "s04_temporal_split.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Generated s04_temporal_split.png")

# --- S05: Pipeline MLlib ---
def make_s05():
    fig, ax = plt.subplots(figsize=(11, 4.2), dpi=300)
    ax.set_xlim(0, 1.1)
    ax.set_ylim(0, 1.0)
    ax.axis("off")

    steps = [
        ("1. Input Data", "area, bedrooms, floors,\nfrontage, district, ward...", "#F3F4F6", "#4B5563"),
        ("2. Log Transform", "log_area = ln(area)\nCờ missing indicator", "#DBEAFE", "#2563EB"),
        ("3. Imputer", "Median Imputation\nHọc riêng trên Train", "#FEF3C7", "#D97706"),
        ("4. Categorical", "StringIndexer (keep)\nOneHotEncoder (no drop)", "#EDE9FE", "#7C3AED"),
        ("5. Assembler & Scale", "VectorAssembler\nStandardScaler (withMean=F)", "#FCE7F3", "#DB2777"),
        ("6. Estimator", "Linear Regression\nregParam=0.05, L2", "#DCFCE7", "#16A34A"),
    ]

    w, h, y = 0.14, 0.50, 0.25
    for i, (title, sub, bg, border) in enumerate(steps):
        x = 0.02 + i * 0.18
        draw_box(ax, x, y, w, h, title, sub, bg=bg, border=border, title_size=9, sub_size=7.5)
        if i < len(steps) - 1:
            draw_arrow(ax, x + w, y + h/2, x + 0.18, y + h/2, "")

    plt.tight_layout()
    plt.savefig(FIG_DIR / "s05_mllib_pipeline.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Generated s05_mllib_pipeline.png")

# --- S06: Trình tự suy luận thời gian thực ---
def make_s06():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.0)
    ax.axis("off")

    draw_box(ax, 0.04, 0.35, 0.18, 0.30, "Next.js Client", "Form ước tính giá\nNhập diện tích, quận...", bg="#EFF6FF", border="#3B82F6")
    draw_box(ax, 0.28, 0.35, 0.18, 0.30, "Next.js Proxy", "Route /api/v1/predict\nForward localhost:8000", bg="#EEF2FF", border="#6366F1")
    draw_box(ax, 0.52, 0.35, 0.20, 0.30, "FastAPI Backend", "Single-worker Lock\nGọi PySpark Resident", bg="#ECFDF5", border="#10B981")
    draw_box(ax, 0.78, 0.35, 0.18, 0.30, "PipelineModel", "Loaded Artifact v1\ntransform(1-row df)", bg="#FDF2F8", border="#EC4899")

    draw_arrow(ax, 0.22, 0.55, 0.28, 0.55, "1. POST JSON")
    draw_arrow(ax, 0.46, 0.55, 0.52, 0.55, "2. Forward")
    draw_arrow(ax, 0.72, 0.55, 0.78, 0.55, "3. transform()")
    draw_arrow(ax, 0.78, 0.42, 0.72, 0.42, "4. log_pred")
    draw_arrow(ax, 0.52, 0.42, 0.46, 0.42, "5. exp() & dải q")
    draw_arrow(ax, 0.28, 0.42, 0.22, 0.42, "6. JSON Result")

    plt.tight_layout()
    plt.savefig(FIG_DIR / "s06_inference_sequence.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Generated s06_inference_sequence.png")

# --- S07: Sơ đồ triển khai Local/LAN ---
def make_s07():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.0)
    ax.axis("off")

    bg_host = patches.FancyBboxPatch((0.05, 0.1), 0.58, 0.8, boxstyle="round,pad=0.02", fc="#F8FAFC", ec="#64748B", lw=2)
    ax.add_patch(bg_host)
    ax.text(0.08, 0.85, "MÁY CHỦ WINDOWS LOCAL (Host PC)", fontsize=11, fontweight="bold", color="#1E293B")

    draw_box(ax, 0.09, 0.55, 0.50, 0.24, "Next.js 15 Web Server (Port 3000)", "Node.js Production Server | Reverse Proxy\nCung cấp giao diện & proxy API /api/v1", bg="#EEF2FF", border="#4F46E5")
    draw_box(ax, 0.09, 0.18, 0.50, 0.30, "FastAPI Service (Port 8000) & PySpark", "Python 3.11 + Spark 3.5.7 (local[4], 2GB/4GB Driver)\nJava 17 Portable + ProjectLocalFileSystem.jar", bg="#ECFDF5", border="#059669")

    draw_arrow(ax, 0.34, 0.55, 0.34, 0.48, "Proxy Request /api/v1")
    draw_arrow(ax, 0.34, 0.48, 0.34, 0.55, "JSON Response")

    draw_box(ax, 0.72, 0.60, 0.24, 0.22, "Trình duyệt trên máy", "http://localhost:3000\nKiểm thử & Thao tác chính", bg="#FEF3C7", border="#D97706")
    draw_box(ax, 0.72, 0.22, 0.24, 0.22, "Thiết bị mạng LAN", "http://192.168.x.x:3000\n(start-local.ps1 -Lan)", bg="#FEF3C7", border="#D97706")

    draw_arrow(ax, 0.72, 0.71, 0.59, 0.71, "HTTP Port 3000")
    draw_arrow(ax, 0.72, 0.33, 0.59, 0.65, "HTTP Port 3000 (LAN)")

    plt.tight_layout()
    plt.savefig(FIG_DIR / "s07_deployment_topology.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Generated s07_deployment_topology.png")

# --- S08: Luồng Kế hoạch mua nhà V5 ---
def make_s08():
    fig, ax = plt.subplots(figsize=(11, 4.5), dpi=300)
    ax.set_xlim(0, 1.1)
    ax.set_ylim(0, 1.0)
    ax.axis("off")

    draw_box(ax, 0.03, 0.55, 0.25, 0.35, "1. Đầu vào Ước tính Spark", "Dải giá tham khảo [Thấp, Điển hình, Cao]\nChuyển trực tiếp sang kế hoạch mua nhà", bg="#DBEAFE", border="#2563EB")
    draw_box(ax, 0.03, 0.10, 0.25, 0.35, "2. Thông số Tài chính cá nhân", "Tiền hiện có, Quỹ dự phòng, Thu nhập\nChi tiêu, Lãi vay, Thời hạn vay, Tỷ lệ vốn", bg="#FEF3C7", border="#D97706")

    draw_box(ax, 0.37, 0.25, 0.32, 0.50, "3. Engine Tính toán TypeScript\n(web/lib/home-plan.ts)", "• Tích lũy tài sản theo tháng\n• Tính thời điểm đủ vốn tự có tối thiểu V0\n• Lịch trả nợ: Niên kim (Annuity) hoặc Gốc đều\n• Kiểm tra dòng tiền tháng đầu sau nhận nhà\n• Stress Test kiểm tra tăng lãi suất", bg="#EDE9FE", border="#7C3AED")

    draw_box(ax, 0.78, 0.25, 0.28, 0.50, "4. Kết quả & Trực quan hóa\n(web/components/home-plan.tsx)", "• Bảng so sánh 3 kịch bản giá\n• Mốc tháng khả thi mua nhà\n• Số tiền trả hàng tháng & dư nợ\n• Biểu đồ tài sản tích lũy vs giá nhà\n• Cảnh báo rủi ro dòng tiền âm", bg="#DCFCE7", border="#16A34A")

    draw_arrow(ax, 0.28, 0.72, 0.37, 0.55, "Snapshot giá")
    draw_arrow(ax, 0.28, 0.28, 0.37, 0.45, "Form giả định")
    draw_arrow(ax, 0.69, 0.50, 0.78, 0.50, "Kết quả mô phỏng")

    plt.tight_layout()
    plt.savefig(FIG_DIR / "s08_home_plan_workflow.png", dpi=300, bbox_inches="tight")
    plt.close()
    print("Generated s08_home_plan_workflow.png")

if __name__ == "__main__":
    make_s01()
    make_s02()
    make_s03()
    make_s04()
    make_s05()
    make_s06()
    make_s07()
    make_s08()
    print("All architecture diagrams created successfully.")
