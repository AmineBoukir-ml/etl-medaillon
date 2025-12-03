import pandas as pd, glob, os
os.makedirs("gold", exist_ok=True)
src = sorted(glob.glob("silver/*.csv"))[-1]
df = pd.read_csv(src, parse_dates=["date"])
gold = df.groupby(["date","magasin"], as_index=False)["ca"].sum()
out = src.replace("silver","gold").replace(".csv","_agg.csv")
gold.to_csv(out, index=False)
print(out)
