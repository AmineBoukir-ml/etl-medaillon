import pandas as pd, os, glob
os.makedirs("silver", exist_ok=True)
src = sorted(glob.glob("bronze/*.csv"))[-1]
df = pd.read_csv(src)
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df = df.dropna(subset=["date","prix","qte"]).drop_duplicates()
df["ca"] = df["prix"]*df["qte"]
out = src.replace("bronze","silver")
df.to_csv(out, index=False)
print(out)
