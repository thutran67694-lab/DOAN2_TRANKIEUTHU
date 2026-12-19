
# ============================================================
# MO HINH CHI PHI THUE XE VAN CHUYEN PHU PHAM NONG NGHIEP
# ============================================================

import os
import math
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# 1. KHAI BAO CAC THONG SO
# ------------------------------------------------------------

SUC_CHUA_XE = 5
CHUYEN_MOI_XE_NGAY = 4

SO_NGAY_TOI_DA = 250

GIA_THUE_XE_NGAY = 900000
CHI_PHI_NHIEN_LIEU_KM = 4000

SO_XE_MIN = 2
SO_XE_MAX = 20

os.makedirs("results", exist_ok=True)
os.makedirs("charts", exist_ok=True)

# ------------------------------------------------------------
# 2. DOC DU LIEU VAN CHUYEN
# ------------------------------------------------------------

df = pd.read_excel(
    "results/phuong_an_van_chuyen.xlsx"
)

print("DA DOC DU LIEU VAN CHUYEN!")

# ------------------------------------------------------------
# 3. TINH CAC THONG SO TONG THE
# ------------------------------------------------------------

tong_khoi_luong = df["Tong_phu_pham"].sum()

tong_so_chuyen = int(
    df["So_chuyen_xe"].sum()
)

tong_quang_duong = df["Tong_quang_duong"].sum()

print("\nTHONG TIN VAN CHUYEN")
print("Tong khoi luong:", round(tong_khoi_luong, 2), "tan")
print("Tong so chuyen:", tong_so_chuyen)
print("Tong quang duong:", round(tong_quang_duong, 2), "km")

# ------------------------------------------------------------
# 4. SO SANH CAC PHUONG AN SO XE
# ------------------------------------------------------------

ket_qua = []

for so_xe in range(SO_XE_MIN, SO_XE_MAX + 1):

    # Nang luc van chuyen trong mot ngay
    nang_luc_ngay = (
        so_xe * CHUYEN_MOI_XE_NGAY * SUC_CHUA_XE
    )

    # So ngay can thiet
    so_ngay = math.ceil(
        tong_so_chuyen /
        (so_xe * CHUYEN_MOI_XE_NGAY)
    )

    # Chi phi thue toan bo doi xe trong thoi gian du an
    chi_phi_thue = (
        so_xe * so_ngay * GIA_THUE_XE_NGAY
    )

    # Chi phi nhien lieu va van hanh theo km
    chi_phi_nhien_lieu = (
        tong_quang_duong * CHI_PHI_NHIEN_LIEU_KM
    )

    # Tong chi phi
    tong_chi_phi = (
        chi_phi_thue + chi_phi_nhien_lieu
    )

    # Kiem tra thoi han
    dap_ung = so_ngay <= SO_NGAY_TOI_DA

    ket_qua.append({
        "So_xe": so_xe,
        "Nang_luc_tan_ngay": nang_luc_ngay,
        "So_ngay": so_ngay,
        "Chi_phi_thue_xe": chi_phi_thue,
        "Chi_phi_nhien_lieu": chi_phi_nhien_lieu,
        "Tong_chi_phi": tong_chi_phi,
        "Dap_ung_250_ngay": "Co" if dap_ung else "Khong"
    })

df_ket_qua = pd.DataFrame(ket_qua)

# ------------------------------------------------------------
# 5. TIM PHUONG AN CO TONG CHI PHI THAP NHAT
# ------------------------------------------------------------

phuong_an_kha_thi = df_ket_qua[
    df_ket_qua["Dap_ung_250_ngay"] == "Co"
]

if phuong_an_kha_thi.empty:

    print("\nKHONG CO PHUONG AN DAP UNG THOI HAN!")

else:

    phuong_an_tot_nhat = phuong_an_kha_thi.loc[
        phuong_an_kha_thi["Tong_chi_phi"].idxmin()
    ]

    print("\n======================================")
    print("PHUONG AN CO CHI PHI THAP NHAT")
    print("======================================")

    print("So xe:", int(phuong_an_tot_nhat["So_xe"]))
    print("So ngay:", int(phuong_an_tot_nhat["So_ngay"]))

    print(
        "Chi phi thue xe:",
        f'{phuong_an_tot_nhat["Chi_phi_thue_xe"]:,.0f}',
        "dong"
    )

    print(
        "Chi phi nhien lieu:",
        f'{phuong_an_tot_nhat["Chi_phi_nhien_lieu"]:,.0f}',
        "dong"
    )

    print(
        "Tong chi phi:",
        f'{phuong_an_tot_nhat["Tong_chi_phi"]:,.0f}',
        "dong"
    )

# ------------------------------------------------------------
# 6. IN BANG SO SANH
# ------------------------------------------------------------

print("\nBANG SO SANH CAC PHUONG AN")

print(
    df_ket_qua.round(2).to_string(index=False)
)

# ------------------------------------------------------------
# 7. LUU KET QUA EXCEL
# ------------------------------------------------------------

df_ket_qua.to_excel(
    "results/so_sanh_chi_phi_thue_xe.xlsx",
    index=False
)

# ------------------------------------------------------------
# 8. VE BIEU DO TONG CHI PHI
# ------------------------------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    df_ket_qua["So_xe"],
    df_ket_qua["Tong_chi_phi"] / 1_000_000_000,
    marker="o"
)

plt.xlabel("So luong xe")
plt.ylabel("Tong chi phi (ty dong)")

plt.title("SO SANH TONG CHI PHI THUE XE")

plt.grid(True)
plt.tight_layout()

plt.savefig(
    "charts/so_sanh_chi_phi_thue_xe.png",
    dpi=300
)

plt.close()

# ------------------------------------------------------------
# 9. VE BIEU DO CHI PHI THUE XE
# ------------------------------------------------------------

plt.figure(figsize=(10, 5))

plt.bar(
    df_ket_qua["So_xe"],
    df_ket_qua["Chi_phi_thue_xe"] / 1_000_000_000
)

plt.xlabel("So luong xe")
plt.ylabel("Chi phi thue xe (ty dong)")

plt.title("CHI PHI THUE XE THEO SO LUONG XE")

plt.tight_layout()

plt.savefig("charts/so_sanh_chi_phi_thue_xe.png")
plt.close()

print("\nDA HOAN THANH TINH CHI PHI THUE XE!")
print("Da luu ket qua vao thu muc results.")
print("Da luu bieu do vao thu muc charts.")