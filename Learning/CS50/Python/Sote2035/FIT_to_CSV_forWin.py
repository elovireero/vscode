import pandas as pd
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo  # Python 3.9+
from pathlib import Path

CSV = Path(r"C:\Users\eero\VScode\Learning\CS50\Python\Sote2035\2025-10-15\374169775106_WELLNESS.csv")

def fit_seconds_to_dt(s):
    # FIT epoch: 1989-12-31 00:00:00 UTC
    if pd.isna(s): 
        return pd.NaT
    base = datetime(1989, 12, 31, tzinfo=timezone.utc)
    return base + timedelta(seconds=int(float(s)))

def load_garmin_fitcsv(csv_path: Path):
    df = pd.read_csv(csv_path)
    # Keep only data rows
    df = df[df["Type"] == "Data"].copy()
    # Build per-row dict from Field k / Value k pairs
    records = []
    for _, row in df.iterrows():
        msg = row["Message"]
        local_no = row["Local Number"]
        fields = {}
        # Walk through pairs: Field 1, Value 1, Field 2, Value 2, ...
        k = 1
        while f"Field {k}" in row and f"Value {k}" in row:
            fname = row.get(f"Field {k}")
            fval  = row.get(f"Value {k}")
            if isinstance(fname, str) and fname != "" and pd.notna(fval):
                fields[fname] = fval
            k += 1
        # Keep the message name too
        fields["_message"] = msg
        fields["_local_no"] = local_no
        records.append(fields)
    out = pd.DataFrame(records)

    # Normalize timestamps (if present as numeric FIT seconds)
    ts_col = None
    if "timestamp" in out.columns:
        ts_col = "timestamp"
    elif "local_timestamp" in out.columns:
        ts_col = "local_timestamp"

    if ts_col:
        out["ts_utc"] = pd.to_numeric(out[ts_col], errors="coerce").map(fit_seconds_to_dt)
        out["ts_local"] = out["ts_utc"].dt.tz_convert(ZoneInfo("Europe/Helsinki"))
        out = out.sort_values("ts_utc")

    return out

df = load_garmin_fitcsv(CSV)
print(df.head(12))
print(df.columns.tolist())
