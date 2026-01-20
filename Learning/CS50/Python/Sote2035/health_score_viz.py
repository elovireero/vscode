import sys, os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

#Run in powershell: "python health_score_viz.py "2025-10-15\mockdata.csv"


def read_and_prepare(path):
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    if "ts_utc" not in df.columns:
        raise ValueError("CSV must contain 'ts_utc'")
    df["ts_utc"] = pd.to_datetime(df["ts_utc"], utc=True, errors="coerce")
    df = df.dropna(subset=["ts_utc"]).sort_values("ts_utc").set_index("ts_utc")

    cols = ["heart_rate","stress_level","respiration_rate","steps","active_calories"]
    for c in cols:
        if c not in df.columns:
            df[c] = np.nan

    for c in ["heart_rate","stress_level","respiration_rate"]:
        df.loc[df[c].fillna(0) == 0, c] = np.nan

    wide = (df[cols]
            .resample("1min")
            .agg(lambda s: s.dropna().iloc[-1] if s.notna().any() else np.nan))

    for c in ["steps","active_calories"]:
        wide[c] = wide[c].ffill(limit=10)
    for c in ["respiration_rate","heart_rate","stress_level"]:
        wide[c] = wide[c].ffill(limit=2)

    def to_deltas(x):
        d = x.diff()
        return d.where(d >= 0)

    wide["step_delta"] = to_deltas(wide["steps"])
    wide["kcal_delta"] = to_deltas(wide["active_calories"])
    wide["inactive"] = (wide["step_delta"].fillna(0) < 5) & (wide["kcal_delta"].fillna(0) == 0)
    return wide

# ---------- scoring (0–100) ----------
def score_respiration(rr_rest):
    if pd.isna(rr_rest): return np.nan
    lo, ideal_lo, ideal_hi, hi = 10.0, 12.0, 18.0, 22.0
    if rr_rest < lo or rr_rest > hi: return 0.0
    if rr_rest <= ideal_lo: return 100.0 * (rr_rest - lo) / (ideal_lo - lo)
    if rr_rest <= ideal_hi: return 100.0
    return 100.0 * (hi - rr_rest) / (hi - ideal_hi)

def score_steps(total_steps):
    if pd.isna(total_steps): return np.nan
    lo, hi, cap = 1000.0, 10000.0, 12000.0
    v = np.clip(total_steps, 0, cap)
    if v <= lo: return 0.0
    if v >= hi: return 100.0
    return 100.0 * (v - lo) / (hi - lo)

def score_stress(stress_median):
    if pd.isna(stress_median): return np.nan
    if stress_median <= 30: return 100.0
    if stress_median >= 80: return 0.0
    if stress_median <= 60: return 100.0 - (stress_median - 30) * (60.0/30.0)
    return 40.0 - (stress_median - 60) * (40.0/20.0)

def score_data_quality(completeness):
    if pd.isna(completeness): return np.nan
    return float(100.0 * np.clip(completeness, 0, 1))

def compute_features(wide):
    wide = wide.copy()
    wide["day"] = wide.index.date

    def rr_rest_for_group(g, inactive):
        vals = g["respiration_rate"][inactive.loc[g.index]]
        if vals.notna().any(): return float(vals.median())
        return float(g["respiration_rate"].median()) if g["respiration_rate"].notna().any() else np.nan

    daily = wide.groupby("day").apply(
        lambda g: pd.Series({
            "rr_rest": rr_rest_for_group(g, wide["inactive"]),
            "steps_total": g["step_delta"].sum(skipna=True),
            "stress_median": g["stress_level"].median(skipna=True),
            "dq": g[["respiration_rate","heart_rate","stress_level","steps","active_calories"]]
                    .notna().any(axis=1).mean()
        })
    ).reset_index()

    return daily

def combine_scores(row):
    comps = {
        "RR": score_respiration(row["rr_rest"]),
        "ACT": score_steps(row["steps_total"]),
        "STR": score_stress(row["stress_median"]),
        "DQ": score_data_quality(row["dq"]),
    }
    weights = {"RR":0.40, "ACT":0.40, "STR":0.10, "DQ":0.10}
    present = {k:v for k,v in comps.items() if not pd.isna(v)}
    if not present: return np.nan, comps, 0.0
    total_w = sum(weights[k] for k in present)
    score_0_100 = sum(present[k] * (weights[k]/total_w) for k in present)
    score_1_10 = 1.0 + 9.0 * (np.clip(score_0_100,0,100)/100.0)
    return round(score_1_10, 1), comps, score_0_100

# ---------- plotting ----------
def plot_dashboard(wide, date_label, score_1_10, comps, out_path):
    # Prepare figure
    fig = plt.figure(figsize=(11, 8))
    gs = fig.add_gridspec(4, 1, height_ratios=[1.1, 0.15, 1, 0.8], hspace=0.5)

    # Title
    title_ax = fig.add_subplot(gs[0,0])
    title_ax.axis("off")
    title_ax.text(0.0, 0.65, f"Digital Twin Health — {date_label}", fontsize=18, fontweight="bold")
    title_ax.text(0.0, 0.30, f"Health Score: {score_1_10}/10", fontsize=24, fontweight="bold")

    # Big horizontal bar (1–10)
    bar_ax = fig.add_subplot(gs[1,0])
    bar_ax.set_xlim(1,10)
    bar_ax.set_ylim(0,1)
    bar_ax.barh([0.5], [score_1_10], height=0.6, align="center")
    bar_ax.set_yticks([])
    bar_ax.set_xlabel("Score (1–10)")
    bar_ax.grid(axis="x", linestyle="--", alpha=0.3)

    # Respiration time-series
    rr_ax = fig.add_subplot(gs[2,0])
    rr = wide["respiration_rate"]
    rr_ax.plot(rr.index, rr.values)
    rr_ax.set_title("Respiration rate (brpm)")
    rr_ax.set_ylabel("brpm")
    rr_ax.grid(True, linestyle="--", alpha=0.3)

    # Steps per minute
    st_ax = fig.add_subplot(gs[3,0])
    steps = wide["step_delta"].fillna(0)
    st_ax.bar(steps.index, steps.values, width=0.015)  # thin bars
    st_ax.set_title("Steps per minute")
    st_ax.set_ylabel("steps")
    st_ax.grid(True, linestyle="--", alpha=0.3)

    # Breakdown box
    text = (
        f"Components (0–100)\n"
        f"• Respiration: {0 if pd.isna(comps['RR']) else int(round(comps['RR']))}\n"
        f"• Activity: {0 if pd.isna(comps['ACT']) else int(round(comps['ACT']))}\n"
        f"• Stress: {0 if pd.isna(comps['STR']) else int(round(comps['STR']))}\n"
        f"• Data quality: {0 if pd.isna(comps['DQ']) else int(round(comps['DQ']))}\n"
    )
    title_ax.text(0.55, 0.35, text, fontsize=12, family="monospace",
                  bbox=dict(facecolor="white", alpha=0.8, boxstyle="round,pad=0.6"))

    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    print(f"Saved report → {out_path}")

def main():
    if len(sys.argv) < 2:
        print('Usage: python health_score_viz.py "Sote2035\\2025-10-15\\mockdata.csv"')
        sys.exit(1)
    path = sys.argv[1]
    if not os.path.exists(path):
        print(f"File not found: {path}")
        sys.exit(1)

    wide = read_and_prepare(path)
    daily = compute_features(wide)
    if daily.empty:
        print("No data after parsing.")
        sys.exit(1)

    # Use first/only day
    row = daily.iloc[0]
    score_1_10, comps, score_0_100 = combine_scores(row)
    date_label = str(row["day"])

    # Output filename next to CSV
    out_path = os.path.join(os.path.dirname(path), f"health_report_{date_label}.png")
    plot_dashboard(wide, date_label, score_1_10, comps, out_path)

    print(f"Date: {date_label} -> Health Score: {score_1_10}/10")
    print(f"Breakdown (0–100): RR={comps['RR']:.0f} | ACT={comps['ACT']:.0f} | STR={comps['STR']:.0f} | DQ={comps['DQ']:.0f}")

if __name__ == "__main__":
    main()
