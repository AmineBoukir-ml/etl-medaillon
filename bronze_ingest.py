import shutil, os, datetime
os.makedirs("bronze", exist_ok=True)
src = "ventes_jour.csv"  # fichier brut
ts = datetime.date.today().isoformat()
dst = f"bronze/ventes_{ts}.csv"
shutil.copy(src, dst)
print(dst)
