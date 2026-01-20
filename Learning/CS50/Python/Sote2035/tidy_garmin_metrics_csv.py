import pandas as pd
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
from pathlib import Path

# Input FIT-converted CSV
CSV_IN = Path(r"Sote2035\2025-10-15\374282004545_METRICS.csv")
CSV_OUT = CSV_IN.with_name(CSV_IN.stem + "_tidy.csv")

FIT_EPOCH = datetime(1989, 12, 31, tzinfo=timezone.utc)
HELSINKI = ZoneInfo("Europe/Helsinki")

# Metrics we care about
WANTED = {
    "heart_rate",
    "stress_level", "stress_level_value",
    "body_battery_level", "body_battery",
    "respiration_rate", "breaths_per_minute",
    "steps", "active_calories",
    "timestamp", "local_timestamp"
}

def fit_seconds_to_dt(x):
    if pd.isna(x):
        return pd.NaT
    try:
        return FIT_EPOCH + timedelta(seconds=int(float(x)))
    except Exception:
        return pd.NaT

def load_garmin_fitcsv(path: Path) -> pd.DataFrame:
    # Load Garmin SDK CSV and keep only Data rows
    df = pd.read_csv(path)
    df = df[df["Type"] == "Data"].copy()

    # Flatten Field/Value pairs per row
    records = []
    for _, row in df.iterrows():
        row_dict = {"_message": row.get("Message")}
        k = 1
        while f"Field {k}" in row and f"Value {k}" in row:
            fname = row.get(f"Field {k}")
            fval  = row.get(f"Value {k}")
            if isinstance(fname, str) and fname != "" and pd.notna(fval):
                if fname in WANTED:
                    row_dict[fname] = fval
            k += 1
        if len(row_dict) > 1:
            records.append(row_dict)

    out = pd.DataFrame(records)

    # --- FIX 1: require timestamp columns and drop rows missing timestamps ---
    ts_candidates = [c for c in ("timestamp", "local_timestamp") if c in out.columns]
    if not ts_candidates:
        # No timestamps at all -> return empty tidy df with expected columns
        return pd.DataFrame(columns=[
            "ts_local", "ts_utc",
            "heart_rate", "stress_level", "body_battery_level",
            "respiration_rate", "steps", "active_calories", "_message"
        ])
    # Keep only rows that actually have a timestamp value
    out = out[out[ts_candidates].notna().any(axis=1)]

    # Normalize aliases if needed
    if "stress_level_value" in out.columns and "stress_level" not in out.columns:
        out["stress_level"] = out["stress_level_value"]
    if "breaths_per_minute" in out.columns and "respiration_rate" not in out.columns:
        out["respiration_rate"] = out["breaths_per_minute"]
    if "body_battery" in out.columns and "body_battery_level" not in out.columns:
        out["body_battery_level"] = out["body_battery"]

    # Process timestamps (prefer 'timestamp', else 'local_timestamp')
    ts_col = "timestamp" if "timestamp" in out.columns else "local_timestamp"
    out["ts_utc"] = pd.to_numeric(out[ts_col], errors="coerce").map(fit_seconds_to_dt)
    out["ts_local"] = out["ts_utc"].dt.tz_convert(HELSINKI)
    out = out.sort_values("ts_utc")

    # Keep only useful columns in a nice order
    keep = [
        "ts_local", "ts_utc",
        "heart_rate", "stress_level", "body_battery_level", "respiration_rate",
        "steps", "active_calories",
        "_message"
    ]
    keep = [c for c in keep if c in out.columns]
    out = out[keep]

    # --- FIX 2: drop invalid respiration readings (-1.0 etc.) ---
    if "respiration_rate" in out.columns:
        out["respiration_rate"] = pd.to_numeric(out["respiration_rate"], errors="coerce")
        # Treat <= 0 as invalid (covers -1.0)
        out.loc[out["respiration_rate"] <= 0, "respiration_rate"] = pd.NA

    return out

# Build tidy df
tidy = load_garmin_fitcsv(CSV_IN)

# --- FIX 3: drop rows that have no metric values at all (just timestamp) ---
metric_cols = [c for c in ["heart_rate", "stress_level", "body_battery_level",
                           "respiration_rate", "steps", "active_calories"]
               if c in tidy.columns]
if metric_cols:
    tidy = tidy[tidy[metric_cols].notna().any(axis=1)]

# Save
CSV_OUT.parent.mkdir(parents=True, exist_ok=True)
tidy.to_csv(CSV_OUT, index=False)

print(f"✅ Wrote: {CSV_OUT}")
print(tidy.head(15))
print("Columns:", tidy.columns.tolist())
