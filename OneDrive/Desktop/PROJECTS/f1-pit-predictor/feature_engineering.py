import pandas as pd

# Load raw data
df = pd.read_csv('data/f1_laps_raw.csv')
print(f"Raw rows: {len(df)}")

# ── Step 1: Drop wet weather laps ──────────────────────────────
df = df[df['Compound'].isin(['SOFT', 'MEDIUM', 'HARD'])]
print(f"After removing wet/intermediate: {len(df)}")

# ── Step 2: Convert LapTime to seconds ────────────────────────
df['LapTimeSec'] = pd.to_timedelta(df['LapTime']).dt.total_seconds()

# ── Step 3: Drop nulls in key columns ─────────────────────────
df = df.dropna(subset=['LapTimeSec', 'TyreLife', 'Compound', 'Position'])
print(f"After dropping nulls: {len(df)}")

# ── Step 3b: Remove outlier laps (safety car, red flag etc) ───
df = df[df['LapTimeSec'] < 200]  # no lap should take more than 200 seconds
print(f"After removing outlier laps: {len(df)}")

# ── Step 4: Create target variable using PitInTime ────────────
# PitInTime has a value on the lap the driver ENTERS the pits
# That is the actual decision lap
df['Pitted'] = df['PitInTime'].notna().astype(int)
print(f"Pit laps: {df['Pitted'].sum()}")
print(f"Non-pit laps: {(df['Pitted'] == 0).sum()}")

# ── Step 5: Lap delta ──────────────────────────────────────────
df['BestLap'] = df.groupby(['Driver', 'GP', 'Year'])['LapTimeSec'].transform('min')
df['LapDelta'] = df['LapTimeSec'] - df['BestLap']

# ── Step 6: Encode compound ────────────────────────────────────
df['CompoundCode'] = df['Compound'].map({'SOFT': 0, 'MEDIUM': 1, 'HARD': 2})

# ── Step 7: Keep only what we need ────────────────────────────
features = ['TyreLife', 'LapDelta', 'CompoundCode', 'LapNumber', 'Pitted']
df_clean = df[features].reset_index(drop=True)

# ── Step 8: Save ───────────────────────────────────────────────
df_clean.to_csv('data/f1_laps_clean.csv', index=False)
print(f"Saved! Final rows: {len(df_clean)}")

# ── Step 9: Verify pit laps look correct ──────────────────────
print("\nSample pit laps — should have HIGH TyreLife and HIGH LapDelta:")
print(df_clean[df_clean['Pitted']==1][['TyreLife','LapDelta','LapNumber']].head(10))
print()
print("LapDelta stats for pit laps:")
print(df_clean[df_clean['Pitted']==1]['LapDelta'].describe())
print()
print("TyreLife stats for pit laps:")
print(df_clean[df_clean['Pitted']==1]['TyreLife'].describe())