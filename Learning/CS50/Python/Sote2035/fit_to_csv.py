from fitparse import FitFile
import pandas as pd

fit = FitFile(r"Sote2035\374282005428_METRICS.fit")

all_data = []
for msg in fit.get_messages():
    row = {"message_type": msg.name}
    for d in msg:
        row[d.name] = d.value
    all_data.append(row)

df = pd.DataFrame(all_data)
csv_path = r"C:\Users\eero\VScode\Learning\CS50\Python\Sote2035\374169775106_WELLNESS_full.csv"
df.to_csv(csv_path, index=False)

print(f"✅ Exported {len(df)} rows to {csv_path}")