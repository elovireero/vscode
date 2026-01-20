import pandas as pd

# --- paths ---
src = r"C:\Users\eero\VScode\Learning\CS50\Python\Sote2035\374169775106_WELLNESS_full.csv"
dst_long  = r"C:\Users\eero\VScode\Learning\CS50\Python\Sote2035\WELLNESS_clean_long.csv"
dst_wide  = r"C:\Users\eero\VScode\Learning\CS50\Python\Sote2035\WELLNESS_clean_wide.csv"

# --- load ---
df = pd.read_csv(src)

# --- parse timestamp + ensure numeric types ---
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
metrics = ["heart_rate", "stress_level_value", "steps", "active_calories", "distance"]
for c in metrics:
    if c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce")

# --- standardize required columns existence ---
for c in ["message_type"] + metrics:
    if c not in df.columns:
        df[c] = pd.Series(dtype="float64") if c in metrics else ""

# --- drop rows with invalid timestamp ---
df = df.dropna(subset=["timestamp"])

# --- remove exact duplicates (same type+timestamp+all metrics) ---
df = df.sort_values("timestamp").drop_duplicates(subset=["message_type","timestamp"] + metrics, keep="first")

# --- keep events OR rows that have at least one metric present ---
has_any_metric = df[metrics].notna().any(axis=1)
is_event = df["message_type"].eq("event")
clean_long = df[ has_any_metric | is_event ].copy()

# --- for convenience, add an event flag column (1 if an event at that timestamp exists) ---
# we’ll compute this at the timestamp level later, but keep the raw long as well
clean_long.to_csv(dst_long, index=False)

# --- make a wide, one-row-per-timestamp summary ---
# event flag: any event at timestamp -> 1
event_flag = (clean_long.query("message_type == 'event'")
              .groupby("timestamp").size()
              .reindex(clean_long["timestamp"].unique(), fill_value=0)
              .pipe(lambda s: (s > 0).astype(int))
             )

# pick one value per timestamp for each metric:
# strategy: first non-null at that timestamp (change to 'max' if steps/distance are cumulative and you prefer max)
agg_map = {m: "first" for m in metrics}
wide = (clean_long
        .query("message_type != 'event'")
        .groupby("timestamp", as_index=True)
        [metrics]
        .agg(agg_map)
        .sort_index()
       )

# attach event_flag
wide["event_flag"] = event_flag.reindex(wide.index, fill_value=0)

# optional: drop rows that are all NaN AND event_flag == 0
all_metrics_nan = wide[metrics].isna().all(axis=1)
wide = wide[~(all_metrics_nan & (wide["event_flag"] == 0))]

# --- save ---
wide.to_csv(dst_wide, index=True)  # index is timestamp

print("✅ Saved:")
print(f"- Long/tidy  : {dst_long}  (keeps events + non-empty metric rows)")
print(f"- Wide/summary: {dst_wide} (1 row per timestamp, with event_flag)")
print("\nQuick check:")
print(wide.head(10))
