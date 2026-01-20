from fitparse import FitFile
from pathlib import Path

src = Path(r"C:\Users\eero\VScode\Learning\CS50\Python\Sote2035\374282005428_METRICS.fit")
fit = FitFile(str(src))

field_names = set()

for msg in fit.get_messages():
    for f in msg:
        field_names.add(f.name)
    if len(field_names) > 50:
        break

print("=== FOUND FIELD NAMES ===")
for name in sorted(field_names):
    print(name)