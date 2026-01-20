import sys
import os
import pandas as pd
import numpy as np

def read_and_prepare(path):
    df = pd.read_csv(path)
    # Normalize column names just in case
    df.columns = [c.strip() for c in df.columns]
    # Parse time (prefer ts_utc for alignment)
    if "ts_utc" not in df.columns:
        raise ValueError("CSV must contain 'ts_utc' column.")
    df["ts_utc"] = pd.to_datetime(df["ts_utc"], utc=True, errors="coerce")
    if df["ts_utc"].isna().all():
        raise ValueError("Cannot parse any 'ts_utc' timestamps.")
    df = df.dropna(subset=["ts_utc"]).sort_values("ts_utc")
    df = df.set_index("ts_utc")

    # Known metrics
    cols = ["heart_rate","stress_level","respiration_rate","steps","active_calories"]
    for c in cols:
        if c not in df.columns:
            df[c] = np.nan

    # Convert zero placeholders to NaN (zeros often mean "unknown" in exports)
    for phys in ["heart_rate","stress_level","respiration_rate"]:
        df.loc[df[phys].fillna(0) == 0, phys] = np.nan

    # Collapse to 1-min grid: take the last non-null per minute
    wide = (df[cols]
            .resample("1min")
            .agg(lambda s: s.dropna().iloc[-1] if s.notna().any() else np.nan))

    # Conservative short forward-fill
    # Cumulative channels can ffill a bit more
    for c in ["steps","active_calories"]:
        wide[c] = wide[c].ffill(limit=10)
    for c in ["respiration_rate","heart_rate","stress_level"]:
        wide[c] = wide[c].ffill(limit=2)

    # Deltas for cumulative channels
    def to_deltas(x):
        d = x.diff()
        d = d.where(d >= 0)  # drop negatives (device reset/rollover)
        return d

    wide["step_delta"] = to_deltas(wide["steps"])
    wide["kcal_delta"] = to_deltas(wide["active_calories"])

    # Activity state
    wide["inactive"] = (wide["step_delta"].fillna(0) < 5) & (wide["kcal_delta"].fillna(0) == 0)

    return wide

# ---- Scoring helpers (0–100) ----
def score_respiration(rr_rest):
    # Triangle score: ideal 12–18; tolerate 10–22; outside → 0
    if pd.isna(rr_rest):
        return np.nan
    lo, ideal_lo, ideal_hi, hi = 10.0, 12.0, 18.0, 22.0
    if rr_rest < lo or rr_rest > hi:
        return 0.0
    if rr_rest <= ideal_lo:
        # map 10->0 to 12->100
        return 100.0 * (rr_rest - lo) / (ideal_lo - lo)
    if rr_rest <= ideal_hi:
        # 12->100 to 18->100 (plateau)
        return 100.0
    # 18->100 down to 22->0
    return 100.0 * (hi - rr_rest) / (hi - ideal_hi)

def score_steps(total_steps):
    if pd.isna(total_steps):
        return np.nan
    # 1k -> 0, 10k -> 100, cap at 12k
    lo, hi, cap = 1000.0, 10000.0, 12000.0
    v = np.clip(total_steps, 0, cap)
    if v <= lo:
        return 0.0
    if v >= hi:
        return 100.0
    return 100.0 * (v - lo) / (hi - lo)

def score_stress(stress_median):
    if pd.isna(stress_median):
        return np.nan
    # Assume 0–100 scale. ≤30 -> ~100; 60 -> 40; ≥80 -> 0 (piecewise linear).
    if stress_median <= 30:
        return 100.0
    if stress_median >= 80:
        return 0.0
    # 30..60: 100 -> 40 ; 60..80: 40 -> 0
    if stress_median <= 60:
        return 100.0 - (stress_median - 30) * (60.0/30.0)  # down to 40 at 60
    return 40.0 - (stress_median - 60) * (40.0/20.0)       # down to 0 at 80

def score_data_quality(completeness):
    if pd.isna(completeness):
        return np.nan
    return float(100.0 * np.clip(completeness, 0, 1))

def compute_features(wide):
    # Day partition (for single-day files this is just one)
    # Use UTC day to avoid DST surprises; adjust to your local TZ if needed
    day = wide.index.date
    wide = wide.copy()
    wide["day"] = day

    # Per-day aggregates
    def rr_rest_for_group(s, idx, inactive):
        # Resting RR: median during inactive minutes; fallback to overall median
        mask = inactive.loc[s.index]
        vals = s[mask]
        if vals.notna().any():
            return float(vals.median())
        return float(s.median()) if s.notna().any() else np.nan

    daily = wide.groupby("day").apply(lambda g: pd.Series({
        "rr_rest": rr_rest_for_group(g["respiration_rate"], g.index, wide["inactive"]),
        "steps_total": g["step_delta"].sum(skipna=True),
        "stress_median": g["stress_level"].median(skipna=True),
        "dq": (g[["respiration_rate","heart_rate","stress_level","steps","active_calories"]]
               .notna().any(axis=1).mean())
    })).reset_index()

    return daily

def combine_scores(row):
    # Component scores (0–100)
    rr_s = score_respiration(row["rr_rest"])
    act_s = score_steps(row["steps_total"])
    str_s = score_stress(row["stress_median"])
    dq_s = score_data_quality(row["dq"])

    comps = {
        "RR": rr_s,
        "ACT": act_s,
        "STR": str_s,
        "DQ": dq_s
    }
    weights = {
        "RR": 0.40,
        "ACT": 0.40,
        "STR": 0.10,
        "DQ": 0.10
    }

    # Renormalize if some components are NaN
    present = {k: v for k, v in comps.items() if not pd.isna(v)}
    if not present:
        return np.nan, comps

    total_w = sum(weights[k] for k in present.keys())
    score_0_100 = sum(present[k] * (weights[k] / total_w) for k in present.keys())

    # Map 0–100 → 1–10
    score_1_10 = 1.0 + 9.0 * (np.clip(score_0_100, 0, 100) / 100.0)
    return round(score_1_10, 1), comps

def main():
    if len(sys.argv) < 2:
        print("Usage: python health_score.py \"Sote2035\\2025-10-15\\mockdata.csv\"")
        sys.exit(1)

    path = sys.argv[1]
    if not os.path.exists(path):
        print(f"File not found: {path}")
        sys.exit(1)

    wide = read_and_prepare(path)
    daily = compute_features(wide)

    # Expect one day; if multiple, print each
    outputs = []
    for _, row in daily.iterrows():
        score, comps = combine_scores(row)
        outputs.append((row["day"], score, comps))

    # Print results
    for d, s, comps in outputs:
        print(f"Date: {d}  ->  Health Score: {s}/10")
        details = []
        if not pd.isna(comps["RR"]):
            details.append(f"Respiration: {comps['RR']:.0f}")
        if not pd.isna(comps["ACT"]):
            details.append(f"Activity: {comps['ACT']:.0f}")
        if not pd.isna(comps["STR"]):
            details.append(f"Stress: {comps['STR']:.0f}")
        if not pd.isna(comps["DQ"]):
            details.append(f"Data quality: {comps['DQ']:.0f}")
        print("  Breakdown (0–100): " + " | ".join(details))

if __name__ == "__main__":
    main()