
# ============================================================
# PHAN TICH DU LIEU PHU PHAM NONG NGHIEP
# ============================================================

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Tao thu muc luu ket qua
os.makedirs("charts", exist_ok=True)
os.makedirs("results", exist_ok=True)

# 2. Doc du lieu
df = pd.read_csv(
    "data/du_lieu_phu_pham.csv",
    encoding="utf-8-sig"
)

print("========== THONG TIN DU LIEU ==========")
print(df.info())

print("\n========== 5 DONG DU LIEU DAU ==========")
print(df.head())

# 3. Kiem tra du lieu thieu
print("\n========== SO LUONG GIA TRI THIEU ==========")
print(df.isnull().sum())

# 4. Thong ke mo ta
print("\n========== THONG KE MO TA ==========")
thong_ke = df.describe()
print(thong_ke)

thong_ke.to_excel(
    "results/thong_ke_du_lieu.xlsx"
)

# 5. Tong hop khoi luong phu pham theo xa
tong_hop_xa = df.groupby("Xa")[["Rom_ra", "Trau"]].sum()

print("\n========== TONG KHOI LUONG THEO XA ==========")
print(tong_hop_xa)

tong_hop_xa.to_excel(
    "results/tong_hop_theo_xa.xlsx"
)

# 6. Bieu do 1: Tong khoi luong theo xa
tong_hop_xa.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Tong khoi luong rom ra va trau theo xa")
plt.xlabel("Xa")
plt.ylabel("Khoi luong (tan)")
plt.xticks(rotation=0)
plt.legend(["Rom ra", "Trau"])
plt.tight_layout()

plt.savefig("charts/bieu_do_phu_pham_theo_xa.png")
plt.close()

# 7. Bieu do 2: Phan bo khoi luong rom ra
plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="Rom_ra",
    bins=25,
    kde=True
)

plt.title("Phan bo khoi luong rom ra")
plt.xlabel("Khoi luong rom ra (tan)")
plt.ylabel("Tan suat")

plt.tight_layout()
plt.savefig("charts/phan_bo_rom_ra.png")
plt.close()

# 8. Bieu do 3: Phan bo khoi luong trau
plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="Trau",
    bins=25,
    kde=True
)

plt.title("Phan bo khoi luong trau")
plt.xlabel("Khoi luong trau (tan)")
plt.ylabel("Tan suat")

plt.tight_layout()
plt.savefig("charts/phan_bo_trau.png")
plt.close()

# 9. Bieu do 4: Ma tran tuong quan
cac_cot = [
    "Dien_tich",
    "Nang_suat",
    "Luong_mua",
    "San_luong_lua",
    "Rom_ra",
    "Trau"
]

plt.figure(figsize=(10, 7))

sns.heatmap(
    df[cac_cot].corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Ma tran tuong quan giua cac bien")
plt.tight_layout()

plt.savefig("charts/ma_tran_tuong_quan.png")
plt.close()

# 10. Bieu do 5: Tong khoi luong theo nam
tong_hop_nam = df.groupby("Nam")[["Rom_ra", "Trau"]].sum()

tong_hop_nam.plot(
    kind="line",
    marker="o",
    figsize=(10, 6)
)

plt.title("Bien dong khoi luong phu pham theo nam")
plt.xlabel("Nam")
plt.ylabel("Khoi luong (tan)")
plt.legend(["Rom ra", "Trau"])
plt.grid(True)
plt.tight_layout()

plt.savefig("charts/bien_dong_theo_nam.png")
plt.close()

# 11. Luu bang tong hop theo nam
tong_hop_nam.to_excel(
    "results/tong_hop_theo_nam.xlsx"
)

# 12. Thong bao hoan thanh
print("\nDA PHAN TICH DU LIEU THANH CONG!")
print("Bang thong ke duoc luu trong thu muc results.")
print("Bieu do duoc luu trong thu muc charts.")
print("Da tao thanh cong 5 bieu do!")
