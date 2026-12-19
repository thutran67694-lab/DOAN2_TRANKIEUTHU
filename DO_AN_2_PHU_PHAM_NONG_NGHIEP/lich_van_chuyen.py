
# ============================================================
# LAP LICH VAN CHUYEN PHU PHAM NONG NGHIEP NAM 2027
# 19 XE TAI - MOI XE TOI DA 4 CHUYEN/NGAY
# ============================================================

import os
import math
import pandas as pd

# ------------------------------------------------------------
# 1. KHAI BAO THONG SO
# ------------------------------------------------------------

SO_XE = 19
CHUYEN_MOI_XE = 4
SUC_CHUA_XE = 5            # Tan/chuyen
CHI_PHI_KM = 4000          # Dong/km

SO_CHUYEN_TOI_DA_MOI_NGAY = SO_XE * CHUYEN_MOI_XE

os.makedirs("results", exist_ok=True)

# ------------------------------------------------------------
# 2. DOC DU LIEU VAN CHUYEN
# ------------------------------------------------------------

df = pd.read_excel(
    "results/phuong_an_van_chuyen.xlsx"
)

print("DA DOC DU LIEU VAN CHUYEN!")

# ------------------------------------------------------------
# 3. KIEM TRA DU LIEU
# ------------------------------------------------------------

cot_can_thiet = [
    "Xa",
    "Rom_ra",
    "Trau",
    "Tong_phu_pham",
    "Khoang_cach_km"
]

for cot in cot_can_thiet:
    if cot not in df.columns:
        raise ValueError(f"Thieu cot du lieu: {cot}")

if df[cot_can_thiet].isna().any().any():
    raise ValueError("Du lieu co gia tri bi thieu!")

# ------------------------------------------------------------
# 4. TAO DANH SACH CAC CHUYEN XE
# ------------------------------------------------------------

danh_sach_chuyen = []

for _, dong in df.iterrows():

    xa = dong["Xa"]
    rom_ra = float(dong["Rom_ra"])
    trau = float(dong["Trau"])
    tong_khoi_luong = float(dong["Tong_phu_pham"])
    khoang_cach = float(dong["Khoang_cach_km"])

    if tong_khoi_luong <= 0:
        continue

    # Tinh so chuyen can thiet tai xa
    so_chuyen = math.ceil(
        tong_khoi_luong / SUC_CHUA_XE
    )

    # Phan bo khoi luong vao tung chuyen
    for chuyen_xa in range(1, so_chuyen + 1):

        khoi_luong = min(
            SUC_CHUA_XE,
            tong_khoi_luong - (chuyen_xa - 1) * SUC_CHUA_XE
        )

        danh_sach_chuyen.append({
            "Xa": xa,
            "Chuyen_tai_xa": chuyen_xa,
            "Khoi_luong": khoi_luong,
            "Rom_ra": rom_ra * khoi_luong / tong_khoi_luong,
            "Trau": trau * khoi_luong / tong_khoi_luong,
            "Khoang_cach_km": khoang_cach
        })

# ------------------------------------------------------------
# 5. LAP LICH CHO 19 XE TAI
# ------------------------------------------------------------

lich = []

for i, chuyen in enumerate(danh_sach_chuyen):

    # Xac dinh ngay van chuyen
    ngay = i // SO_CHUYEN_TOI_DA_MOI_NGAY + 1

    # Vi tri chuyen trong ngay
    vi_tri = i % SO_CHUYEN_TOI_DA_MOI_NGAY

    # Phan bo xe
    xe = vi_tri // CHUYEN_MOI_XE + 1

    # So chuyen cua xe trong ngay
    chuyen_trong_ngay = vi_tri % CHUYEN_MOI_XE + 1

    # Quang duong ca di va ve
    tong_quang_duong = chuyen["Khoang_cach_km"] * 2

    # Chi phi van hanh theo km
    chi_phi = tong_quang_duong * CHI_PHI_KM

    lich.append({
        "Ngay": ngay,
        "Xe": f"Xe_{xe}",
        "Chuyen_trong_ngay": chuyen_trong_ngay,
        "Xa": chuyen["Xa"],
        "Chuyen_tai_xa": chuyen["Chuyen_tai_xa"],
        "Khoi_luong_tan": chuyen["Khoi_luong"],
        "Rom_ra_tan": chuyen["Rom_ra"],
        "Trau_tan": chuyen["Trau"],
        "Khoang_cach_mot_chieu_km": chuyen["Khoang_cach_km"],
        "Tong_quang_duong_km": tong_quang_duong,
        "Chi_phi_van_hanh_dong": chi_phi
    })

df_lich = pd.DataFrame(lich)

# ------------------------------------------------------------
# 6. TONG HOP THEO XA
# ------------------------------------------------------------

tong_hop_xa = df_lich.groupby("Xa").agg(
    Tong_khoi_luong=("Khoi_luong_tan", "sum"),
    Tong_so_chuyen=("Khoi_luong_tan", "count"),
    Tong_quang_duong=("Tong_quang_duong_km", "sum"),
    Chi_phi_van_hanh=("Chi_phi_van_hanh_dong", "sum")
).reset_index()

# ------------------------------------------------------------
# 7. TONG HOP THEO NGAY
# ------------------------------------------------------------

tong_hop_ngay = df_lich.groupby("Ngay").agg(
    So_chuyen=("Khoi_luong_tan", "count"),
    Tong_khoi_luong=("Khoi_luong_tan", "sum"),
    Tong_quang_duong=("Tong_quang_duong_km", "sum"),
    Chi_phi_van_hanh=("Chi_phi_van_hanh_dong", "sum")
).reset_index()

# ------------------------------------------------------------
# 8. TONG HOP THEO XE
# ------------------------------------------------------------

tong_hop_xe = df_lich.groupby("Xe").agg(
    So_chuyen=("Khoi_luong_tan", "count"),
    Tong_khoi_luong=("Khoi_luong_tan", "sum"),
    Tong_quang_duong=("Tong_quang_duong_km", "sum"),
    Chi_phi_van_hanh=("Chi_phi_van_hanh_dong", "sum")
).reset_index()

# ------------------------------------------------------------
# 9. TINH TONG KET
# ------------------------------------------------------------

tong_khoi_luong = df_lich["Khoi_luong_tan"].sum()
tong_chuyen = len(df_lich)
tong_ngay = int(df_lich["Ngay"].max())
tong_quang_duong = df_lich["Tong_quang_duong_km"].sum()
tong_chi_phi_van_hanh = df_lich["Chi_phi_van_hanh_dong"].sum()

# ------------------------------------------------------------
# 10. IN KET QUA
# ------------------------------------------------------------

print("\n==========================================")
print("KET QUA LAP LICH VAN CHUYEN")
print("==========================================")

print("So luong xe:", SO_XE)
print("So chuyen toi da moi xe/ngay:", CHUYEN_MOI_XE)
print("Suc chua xe:", SUC_CHUA_XE, "tan")

print("\nTong so chuyen:", tong_chuyen)
print("Tong so ngay:", tong_ngay)
print("Tong khoi luong:", round(tong_khoi_luong, 2), "tan")
print("Tong quang duong:", round(tong_quang_duong, 2), "km")
print("Chi phi van hanh:", f"{tong_chi_phi_van_hanh:,.0f}", "dong")

print("\nTONG HOP THEO XA:")
print(tong_hop_xa.round(2).to_string(index=False))

print("\nTONG HOP THEO XE:")
print(tong_hop_xe.round(2).to_string(index=False))

print("\nLICH VAN CHUYEN 10 CHUYEN DAU:")
print(df_lich.head(10).round(2).to_string(index=False))

# ------------------------------------------------------------
# 11. XUAT KET QUA RA EXCEL
# ------------------------------------------------------------

with pd.ExcelWriter(
    "results/lich_van_chuyen_2027.xlsx"
) as writer:

    df_lich.to_excel(
        writer,
        sheet_name="Lich_chi_tiet",
        index=False
    )

    tong_hop_xa.to_excel(
        writer,
        sheet_name="Tong_hop_theo_xa",
        index=False
    )

    tong_hop_ngay.to_excel(
        writer,
        sheet_name="Tong_hop_theo_ngay",
        index=False
    )

    tong_hop_xe.to_excel(
        writer,
        sheet_name="Tong_hop_theo_xe",
        index=False
    )

print("\nDA XUAT FILE EXCEL THANH CONG!")
print("File: results/lich_van_chuyen_2027.xlsx")
