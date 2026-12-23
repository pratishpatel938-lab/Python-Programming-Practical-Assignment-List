# Pratish patel (RU-25-11002)
import numpy as np

rng = np.random.default_rng(42)

# Create (30, 4) daily matrix and a (3, 10, 4) block view
daily = rng.integers(50, 250, size=120).astype(float).reshape(30, 4)
blocks = daily.reshape(3, 10, 4)  # 3 blocks x 10 days x 4 stores

# Inject invalid values, then replace them with per-store masked medians
daily[[2, 14, 27], [1, 3, 0]] = [-15.0, np.nan, -1.0]
invalid = ~np.isfinite(daily) | (daily <= 0)
col_medians = np.ma.median(np.ma.masked_array(daily, mask=invalid), axis=0).filled(0.0)
clean = np.where(invalid, col_medians, daily)

# Stats across days (axis=0)
print("totals:", clean.sum(axis=0))
print("means:", clean.mean(axis=0).round(1))
print("stds:", clean.std(axis=0).round(1))
print("peak_day_idx:", clean.argmax(axis=0))

# Slice: 2nd 10-day block, 3rd store
print("block2_store3_mean:", blocks[1, :, 2].mean().round(1))

# Boolean indexing: values above 90th percentile
p90 = np.percentile(clean, 90)
print("outliers_gt_p90:", clean[clean > p90])

# Broadcasting: +18% tax and daily % share per store
taxed = clean * 1.18
daily_share_pct = clean / clean.sum(axis=1, keepdims=True) * 100
print("day1_taxed:", taxed[0].round(1))
print("day1_share_%:", daily_share_pct[0].round(1))