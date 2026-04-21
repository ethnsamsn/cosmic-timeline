import pandas as pd
import numpy as np
import plotly.graph_objects as go

print("All libraries imported successfully")

df = pd.read_csv('data/hygdata_v42.csv.gz', nrows=100)
print(f"\n✓ HYG database loaded: {len(df)} rows (sample)")
print(f"✓ Columns: {list(df.columns[:10])}...")
print("\n✅ Setup successfully completed!")