
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# ==========================================
# 1. TAO THU MUC KET QUA
# ==========================================

Path("results").mkdir(exist_ok=True)

# ==========================================
# 2. DOC DU LIEU VA MO HINH
# ==========================================

df = pd.read_csv("data/du_lieu_phu_pham.csv")

models = joblib.load("models/cac_mo_hinh.pkl")

model_rom = models["Linear Regression"]
model_trau = models["Gradient Boosting"]

print("Da doc du lieu va mo hinh thanh cong!")

# ==========================================
# 3. TAO DU LIEU DAU VAO NAM 2027
# ==========================================

du_lieu_2027 = []

for xa in sorted(df["Xa"].unique()):
    data_xa = df[df["Xa"] == xa]

    for thang in range(1, 13):

        dong = data_xa[
            (data_xa["Nam"] == 2026) &
            (data_xa["Thang"] == thang)
        ]

        if dong.empty:
            dong = data_xa[
                data_xa["Thang"] == thang
            ].sort_values("Nam").tail(1)

        if dong.empty:
            continue

        dong = dong.iloc[0]

        du_lieu_2027.append({
            "Xa": xa,
            "Nam": 2027,
            "Thang": thang,
            "Dien_tich": dong["Dien_tich"],
            "Nang_suat": dong["Nang_suat"],
            "Luong_mua": dong["Luong_mua"],
            "San_luong_lua": dong["San_luong_lua"]
        })

X_2027 = pd.DataFrame(du_lieu_2027)

# ==========================================
# 4. DU BAO ROM RA VA TRAU
# ==========================================

cot_dau_vao = [
    "Xa",
    "Nam",
    "Thang",
    "Dien_tich",
    "Nang_suat",
    "Luong_mua",
    "San_luong_lua"
]

# Moi mo hinh tra ve 2 cot:
# Cot 0: Rom ra
# Cot 1: Trau

pred_rom = model_rom.predict(X_2027[cot_dau_vao])
pred_trau = model_trau.predict(X_2027[cot_dau_vao])

X_2027["Rom_ra"] = pred_rom[:, 0]
X_2027["Trau"] = pred_trau[:, 1]

# Khong cho phep khoi luong am
X_2027["Rom_ra"] = X_2027["Rom_ra"].clip(lower=0)
X_2027["Trau"] = X_2027["Trau"].clip(lower=0)

# ==========================================
# 5. TINH TONG PHU PHAM
# ==========================================

X_2027["Tong_phu_pham"] = (
    X_2027["Rom_ra"] + X_2027["Trau"]
)

cot_so = ["Rom_ra", "Trau", "Tong_phu_pham"]
X_2027[cot_so] = X_2027[cot_so].round(2)

# ==========================================
# 6. TONG HOP THEO XA
# ==========================================

tong_hop_xa = X_2027.groupby("Xa")[
    cot_so
].sum().reset_index()

tong_hop_xa[cot_so] = tong_hop_xa[cot_so].round(2)

# ==========================================
# 7. TONG HOP THEO THANG
# ==========================================

tong_hop_thang = X_2027.groupby("Thang")[
    cot_so
].sum().reset_index()

tong_hop_thang[cot_so] = tong_hop_thang[cot_so].round(2)

# ==========================================
# 8. LUU FILE EXCEL
# ==========================================

with pd.ExcelWriter(
    "results/du_bao_2027.xlsx",
    engine="openpyxl"
) as writer:

    X_2027.to_excel(
        writer,
        sheet_name="Du bao chi tiet",
        index=False
    )

    tong_hop_xa.to_excel(
        writer,
        sheet_name="Tong hop theo xa",
        index=False
    )

    tong_hop_thang.to_excel(
        writer,
        sheet_name="Tong hop theo thang",
        index=False
    )

# ==========================================
# 9. HIEN THI KET QUA
# ==========================================

print("\n===== DU BAO NAM 2027 =====")
print(X_2027.head(10).to_string(index=False))

print("\n===== TONG HOP THEO XA =====")
print(tong_hop_xa.to_string(index=False))

print("\n===== TONG HOP THEO THANG =====")
print(tong_hop_thang.to_string(index=False))

print("\n===== TONG KHOI LUONG NAM 2027 =====")
print(X_2027[cot_so].sum().round(2))

print("\n===================================")
print("DU BAO NAM 2027 HOAN TAT!")
print("Da luu: results/du_bao_2027.xlsx")
print("===================================")
