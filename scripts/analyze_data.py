import pandas as pd

# Load the full dataset
df = pd.read_csv('data/hygdata_v42.csv.gz')
print(f"Total stars: {len(df):,}\n")

# Show ALL column names
print("ALL COLUMNS:")
print("=" * 60)
for i, col in enumerate(df.columns, 1):
    non_null = df[col].notna().sum()
    pct = (non_null / len(df)) * 100
    print(f"{i:2d}. {col:15s} - {non_null:8,} values ({pct:5.1f}%)")

# Show key columns for HR diagram
print("\n" + "=" * 60)
print("SAMPLE DATA (first 5 stars):")
print("=" * 60)
hr_cols = [c for c in ['id', 'proper', 'mag', 'absmag', 'ci', 'spect', 'lum', 'dist'] if c in df.columns]
print(df[hr_cols].head())

# Check HR diagram readiness
print("\n" + "=" * 60)
print("HR DIAGRAM DATA AVAILABILITY:")
print("=" * 60)
if 'ci' in df.columns and 'absmag' in df.columns:
    complete = df[['ci', 'absmag']].notna().all(axis=1).sum()
    print(f"Stars with color index (ci) + absolute mag: {complete:,}")
if 'lum' in df.columns:
    has_lum = df['lum'].notna().sum()
    print(f"Stars with luminosity data: {has_lum:,}")