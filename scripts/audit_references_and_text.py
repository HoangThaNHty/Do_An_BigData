import sys, re
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

with open('deliverables/BAO_CAO_DO_AN_NHOM18.md', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Check all equation references like (2.x)
eq_refs = re.findall(r'\(2\.\d+\)', text)
print(f"Total equation references (2.x): {len(eq_refs)}")
from collections import Counter
eq_counts = Counter(eq_refs)
for k in sorted(eq_counts.keys(), key=lambda x: int(x[3:-1])):
    print(f"Eq {k}: cited {eq_counts[k]} times")

# 2. Check all Figure references like Hình 3.x
fig_refs = re.findall(r'Hình 3\.\d+', text)
fig_counts = Counter(fig_refs)
print(f"\nTotal Figure references: {len(fig_refs)}")
for k in sorted(fig_counts.keys(), key=lambda x: int(x.split('.')[1])):
    print(f"{k}: cited {fig_counts[k]} times")

# 3. Check all Table references like Bảng 3.x or Bảng 1.x
tbl_refs = re.findall(r'Bảng [13]\.\d+', text)
tbl_counts = Counter(tbl_refs)
print(f"\nTotal Table references: {len(tbl_refs)}")
for k in sorted(tbl_counts.keys()):
    print(f"{k}: cited {tbl_counts[k]} times")
