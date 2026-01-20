import pandas as pd
from fitparse import FitFile
from pathlib import Path

# --- paths ---
SRC = Path(r"C:\Users\eero\VScode\Learning\CS50\Python\Sote2035\374282005428_METRICS.fit")
OUT = Path(r"C:\Users\eero\VScode\Learning\CS50\Python\Sote2035\METRICS_extracted.csv")

# --- helper ---
def first_present(d, keys):
    for k in keys:
        if k in d and d[k] is not None:
            return d[k]
    return None

# --- open FIT (cast Path -> str) ---
fit = FitFile(str(SRC))

records = []
seen_fields = set()
seen_msg_names = set()
sample_messages = []

for msg in fit.get_messages():
    name = msg.name
    seen_msg_names.add(name)

    d = {f.name: f.value for f in msg}
    for k in d.keys():
        seen_fields.add(k)

    # Keep a small sample for diagnostics
    if len(sample_messages) < 8:
        sample_messages.append((name, {k: d[k] for k in list(d)[:10]}))

    ts = d.get("timestamp")
    if ts is None:
        continue

    rec = {
        "timestamp": ts,
        "heart_rate": first_present(d, ["heart_rate", "current_heart_rate"]),
        "stress_level": first_present(d, ["stress_level", "stress_level_value", "stress"]),
        "body_battery": first_present(d, ["body_battery_level", "body_battery", "body_battery_value", "battery_level"]),
        "respiration_rate": first_present(d, ["respiration_rate", "current_respiration_rate", "breaths_per_minute"]),
        "message_name": name,
    }

    # Only keep rows that have at least one metric
    if any(rec[k] is not None for k in ("heart_rate", "stress_level", "body_battery", "respiration_rate")):
        records.append(rec)

print(f"Messages seen: {len(seen_msg_names)} types -> {sorted(list(seen_msg_names))[:12]}{' ...' if len(seen_msg_names)>12 else ''}")
print(f"Unique field names found: {len(seen_fields)}")

if not records:
    print("\n⚠️ No metric rows extracted (with the field names we tried).")
    print("Here are a few sample messages/fields to guide mapping:\n")
    for i, (nm, sample) in enumerate(sample_messages, 1):
        print(f"#{i} msg={nm} -> keys: {list(sample.keys())}")
    raise SystemExit(0)

# Build DataFrame safely
df = pd.DataFrame.from_records(records)

# Clean
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
df = df.dropna(subset=["timestamp"]).sort_values("timestamp")

# Drop exact duplicates (same ts + values)
df = df.drop_duplicates(subset=["timestamp","heart_rate","stress_level","body_battery","respiration_rate"])

# Collapse to one row per timestamp: first non-null per field
df = (df.set_index("timestamp")
        .groupby(level=0)
        .agg({
            "heart_rate": "first",
            "stress_level": "first",
            "body_battery": "first",
            "respiration_rate": "first",
        })
        .reset_index()
     )

df.to_csv(OUT, index=False)
print(f"\n✅ Saved: {OUT}")
print(df.head(10))
print("\nSummary:")
print(df.describe(include='all'))
