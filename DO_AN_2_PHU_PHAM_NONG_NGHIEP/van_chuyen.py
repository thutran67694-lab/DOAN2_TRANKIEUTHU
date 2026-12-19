
# ============================================================
# LAP PHUONG AN VAN CHUYEN PHU PHAM NONG NGHIEP NAM 2027
# ============================================================

import os
import math
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# 1. TAO THU MUC LUU KET QUA
# ------------------------------------------------------------

os.makedirs("results", exist_ok=True)
os.makedirs("charts", exist_ok=True)

# ------------------------------------------------------------
# 2. DOC DU LIEU DU BAO NAM 2027
# ------------------------------------------------------------

df = pd.read_excel("results/tong_hop_du_bao.xlsx")

print("DA DOC DU LIEU DU BAO THANH CONG!")

# ------------------------------------------------------------
# 3. KHAI BAO THONG SO VAN CHUYEN
# ------------------------------------------------------------

suc_chua_xe = 5
chi_phi_km = 12000

khoang_cach = {
    "Xa_A": 8,
    "Xa_B": 13,
    "Xa_C": 18,
    "Xa_D": 24,
    "Xa_E": 30
}

# ------------------------------------------------------------
# 4. TINH TONG KHOI LUONG PHU PHAM
# ------------------------------------------------------------

df["Tong_phu_pham"] = df["Rom_ra"] + df["Trau"]

# ------------------------------------------------------------
# 5. TINH SO CHUYEN XE
# ------------------------------------------------------------

df["So_chuyen_xe"] = df["Tong_phu_pham"].apply(
    lambda x: math.ceil(x / suc_chua_xe)
)

# ------------------------------------------------------------
# 6. TINH QUANG DUONG VAN CHUYEN
# ------------------------------------------------------------

df["Khoang_cach_km"] = df["Xa"].map(khoang_cach)

if df["Khoang_cach_km"].isna().any():
    raise ValueError("Co xa chua duoc khai bao khoang cach!")

# Quang duong di va ve
df["Tong_quang_duong"] = (
    df["So_chuyen_xe"] * df["Khoang_cach_km"] * 2
)

# ------------------------------------------------------------
# 7. TINH CHI PHI VAN CHUYEN
# ------------------------------------------------------------

df["Chi_phi_van_chuyen"] = (
    df["Tong_quang_duong"] * chi_phi_km
)

# ------------------------------------------------------------
# 8. TONG HOP KET QUA
# ------------------------------------------------------------

tong_khoi_luong = df["Tong_phu_pham"].sum()
tong_chuyen = df["So_chuyen_xe"].sum()
tong_quang_duong = df["Tong_quang_duong"].sum()
tong_chi_phi = df["Chi_phi_van_chuyen"].sum()

print("\n========== KET QUA VAN CHUYEN ==========")

print(
    df[
        [
            "Xa",
            "Rom_ra",
            "Trau",
            "Tong_phu_pham",
            "So_chuyen_xe",
            "Khoang_cach_km",
            "Tong_quang_duong",
            "Chi_phi_van_chuyen"
        ]
    ].round(2).to_string(index=False)
)

print("\n========== TONG KET ==========")

print("Tong khoi luong:", round(tong_khoi_luong, 2), "tan")
print("Tong so chuyen xe:", tong_chuyen)
print("Tong quang duong:", round(tong_quang_duong, 2), "km")
print("Tong chi phi:", f"{tong_chi_phi:,.0f}", "dong")

# ------------------------------------------------------------
# 9. LUU KET QUA RA EXCEL
# ------------------------------------------------------------

df.to_excel(
    "results/phuong_an_van_chuyen.xlsx",
    index=False
)

print("\nDa luu file Excel thanh cong!")

# ------------------------------------------------------------
# 10. VE BIEU DO SO CHUYEN XE
# ------------------------------------------------------------

plt.figure(figsize=(9, 5))

plt.bar(df["Xa"], df["So_chuyen_xe"])

plt.title("SO CHUYEN XE VAN CHUYEN THEO XA NAM 2027")
plt.xlabel("Xa")
plt.ylabel("So chuyen xe")

plt.tight_layout()

plt.savefig(
    "charts/so_chuyen_xe_theo_xa.png",
    dpi=300
)

plt.close()

# ------------------------------------------------------------
# 11. VE BIEU DO CHI PHI VAN CHUYEN
# ------------------------------------------------------------

plt.figure(figsize=(9, 5))

plt.bar(df["Xa"], df["Chi_phi_van_chuyen"])

plt.title("CHI PHI VAN CHUYEN THEO XA NAM 2027")
plt.xlabel("Xa")
plt.ylabel("Chi phi (dong)")

plt.tight_layout()

plt.savefig(
    "charts/chi_phi_van_chuyen.png",
    dpi=300
)

plt.close()

print("\nDA HOAN THANH CHUONG TRINH VAN CHUYEN!")
