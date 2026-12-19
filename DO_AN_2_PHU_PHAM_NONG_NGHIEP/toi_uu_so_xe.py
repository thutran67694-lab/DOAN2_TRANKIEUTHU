
# ============================================================
# TOI UU SO LUONG XE VAN CHUYEN PHU PHAM NONG NGHIEP
# ============================================================

import os
import math
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# 1. THONG SO BAI TOAN
# ------------------------------------------------------------

SUC_CHUA_XE = 5
CHUYEN_MOI_NGAY = 4
SO_NGAY_TOI_DA = 250

SO_XE_MIN = 2
SO_XE_MAX = 20

os.makedirs("results", exist_ok=True)
os.makedirs("charts", exist_ok=True)

# ------------------------------------------------------------
# 2. DOC DU LIEU DU BAO
# ------------------------------------------------------------

df = pd.read_excel(
    "results/tong_hop_du_bao.xlsx"
)

tong_phu_pham = (
    df["Rom_ra"].sum() + df["Trau"].sum()
)

print("TONG KHOI LUONG PHU PHAM:",
      round(tong_phu_pham, 2), "tan")

# ------------------------------------------------------------
# 3. TINH TOAN CAC PHUONG AN SO XE
# ------------------------------------------------------------

ket_qua = []

for so_xe in range(SO_XE_MIN, SO_XE_MAX + 1):

    # Nang luc van chuyen moi ngay
    nang_luc_ngay = (
        so_xe * CHUYEN_MOI_NGAY * SUC_CHUA_XE
    )

    # So ngay can thiet
    so_ngay = math.ceil(
        tong_phu_pham / nang_luc_ngay
    )

    # Kiem tra kha nang hoan thanh trong 250 ngay
    dap_ung = so_ngay <= SO_NGAY_TOI_DA

    ket_qua.append({
        "So_xe": so_xe,
        "Nang_luc_tan_ngay": nang_luc_ngay,
        "So_ngay_can": so_ngay,
        "So_ngay_toi_da": SO_NGAY_TOI_DA,
        "Dap_ung_ke_hoach": "Co" if dap_ung else "Khong"
    })

# Chuyen sang DataFrame
df_ket_qua = pd.DataFrame(ket_qua)

# ------------------------------------------------------------
# 4. TIM PHUONG AN IT XE NHAT
# ------------------------------------------------------------

phuong_an = df_ket_qua[
    df_ket_qua["Dap_ung_ke_hoach"] == "Co"
]

if len(phuong_an) > 0:

    xe_toi_uu = int(phuong_an.iloc[0]["So_xe"])

    ngay_toi_uu = int(
        phuong_an.iloc[0]["So_ngay_can"]
    )

    print("\nPHUONG AN DE XUAT")
    print("So xe:", xe_toi_uu)
    print("So ngay:", ngay_toi_uu)

else:
    print("\nKhong co phuong an dap ung ke hoach!")

# ------------------------------------------------------------
# 5. IN BANG SO SANH
# ------------------------------------------------------------

print("\nBANG SO SANH CAC PHUONG AN")
print(df_ket_qua.to_string(index=False))

# ------------------------------------------------------------
# 6. LUU EXCEL
# ------------------------------------------------------------

df_ket_qua.to_excel(
    "results/so_sanh_so_luong_xe.xlsx",
    index=False
)

# ------------------------------------------------------------
# 7. VE BIEU DO SO XE VA SO NGAY
# ------------------------------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    df_ket_qua["So_xe"],
    df_ket_qua["So_ngay_can"],
    marker="o"
)

plt.axhline(
    y=SO_NGAY_TOI_DA,
    linestyle="--",
    label="250 ngay"
)

plt.xlabel("So luong xe")
plt.ylabel("So ngay van chuyen")
plt.title("SO SANH SO XE VA THOI GIAN VAN CHUYEN")
plt.legend()
plt.grid(True)

plt.tight_layout()

plt.savefig(
    "charts/so_sanh_so_xe_va_so_ngay.png",
    dpi=300
)

plt.close()

print("\nDA HOAN THANH TOI UU SO LUONG XE!")
