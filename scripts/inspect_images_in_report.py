import sys
from pathlib import Path
import re
from PIL import Image

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"d:\slider\real-estate-bigdata")
md_path = ROOT / "deliverables/BAO_CAO_DO_AN_NHOM18.md"
lines = md_path.read_text(encoding="utf-8").splitlines()

print(f"Total lines in markdown: {len(lines)}")

img_pattern = re.compile(r'^!\[(.*?)\]\((.*?)\)')
figures = []

for idx, line in enumerate(lines):
    m = img_pattern.match(line.strip())
    if m:
        alt = m.group(1)
        rel_path = m.group(2).replace('../', '')
        full_path = ROOT / rel_path
        figures.append((idx + 1, alt, rel_path, full_path))

print(f"\nTotal figures found: {len(figures)}\n")

for i, (line_no, alt, rel, p) in enumerate(figures):
    exists = p.exists()
    info = "MISSING!"
    if exists:
        try:
            with Image.open(p) as img:
                info = f"{img.size[0]}x{img.size[1]} px, format={img.format}, mode={img.mode}"
        except Exception as e:
            info = f"Error reading: {e}"
    print(f"[{i+1}] Line {line_no}: {alt}")
    print(f"    Path: {rel} | Status: {info}")
    
    # Check if next line or nearby line is also an image
    if i + 1 < len(figures):
        next_line_no = figures[i+1][0]
        line_diff = next_line_no - line_no
        if line_diff <= 15:
            print(f"    ⚠️ WARNING: Very close to next image (Line {next_line_no}, diff={line_diff} lines)!")

