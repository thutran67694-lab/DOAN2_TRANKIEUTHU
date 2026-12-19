
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# ==========================================
# 1. TAO THU MUC KET QUA
# ==========================================

Path("results").mkdir(exist_ok=True)

# ==========================================
# 2. DOC DU LIEU
# ==========================================

df = pd.read_csv("data/du_lieu_phu_pham.csv")

# ==========================================
# 3. DOC MO HINH DA HUAN LUYEN
# ==========================================

models = joblib.load("models/cac_mo_hinh.pkl")

model_rom = models["Linear Regression"]
model_trau = models["Gradient Boosting"]

print("Da doc du lieu va mo hinh thanh cong!")

# ==========================================
# 4. TAO DU LIEU DAU VAO NAM 2027
# ==========================================

du_lieu_2027 = []

for xa in sorted(df["Xa"].unique()):

    data_xa = df[df["Xa"] == xa]

    for thang in range(1, 13):

        # Lay du lieu cung thang nam 2026
        dong = data_xa[
            (data_xa["Nam"] == 2026) &
            (data_xa["Thang"] == thang)
        ]

        # Neu khong co thi lay nam gan nhat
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

if X_2027.empty:
    raise ValueError("Khong tao duoc du lieu dau vao nam 2027!")

print("So dong du lieu du bao:", len(X_2027))

# ==========================================
# 5. CHUAN BI CAC COT DAU VAO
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

# ==========================================
# 6. DU BAO ROM RA VA TRAU
# ==========================================

# Ca hai mo hinh deu du bao 2 dau ra:
# Cot 0 la Rom_ra
# Cot 1 la Trau

pred_rom = model_rom.predict(
    X_2027[cot_dau_vao]
)

pred_trau = model_trau.predict(
    X_2027[cot_dau_vao]
)

# Kiem tra kich thuoc ket qua
if pred_rom.ndim != 2 or pred_rom.shape[1] != 2:
    raise ValueError("Mo hinh Linear Regression khong tra ve 2 cot!")

if pred_trau.ndim != 2 or pred_trau.shape[1] != 2:
    raise ValueError("Mo hinh Gradient Boosting khong tra ve 2 cot!")

# Lay cot du bao tuong ung
X_2027["Rom_ra"] = pred_rom[:, 0]
X_2027["Trau"] = pred_trau[:, 1]

print("Da du bao xong rom ra va trau!")

# ==========================================
# 7. XU LY GIA TRI AM
# ==========================================

X_2027["Rom_ra"] = X_2027["Rom_ra"].clip(lower=0)
X_2027["Trau"] = X_2027["Trau"].clip(lower=0)

# ==========================================
# 8. TINH TONG PHU PHAM
# ==========================================

X_2027["Tong_phu_pham"] = (
    X_2027["Rom_ra"] + X_2027["Trau"]
)

cot_so = [
    "Rom_ra",
    "Trau",
    "Tong_phu_pham"
]

X_2027[cot_so] = X_2027[cot_so].round(2)

# ==========================================
# 9. TONG HOP THEO XA
# ==========================================

tong_hop_xa = X_2027.groupby("Xa")[
    cot_so
].sum().reset_index()

tong_hop_xa[cot_so] = tong_hop_xa[cot_so].round(2)

# ==========================================
# 10. TONG HOP THEO THANG
# ==========================================

tong_hop_thang = X_2027.groupby("Thang")[
    cot_so
].sum().reset_index()

tong_hop_thang[cot_so] = tong_hop_thang[cot_so].round(2)

# ==========================================
# 11. LUU FILE EXCEL
# ==========================================

duong_dan = "results/du_bao_2027.xlsx"

with pd.ExcelWriter(
    duong_dan,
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
# 12. HIEN THI KET QUA
# ==========================================

print("\n========== DU BAO NAM 2027 ==========")

print("\n5 KET QUA DAU TIEN:")
print(X_2027.head().to_string(index=False))

print("\nTONG HOP THEO XA:")
print(tong_hop_xa.to_string(index=False))

print("\nTONG HOP THEO THANG:")
print(tong_hop_thang.to_string(index=False))

print("\nTONG KHOI LUONG NAM 2027:")
print(X_2027[cot_so].sum().round(2))

print("\n====================================")
print("DU BAO NAM 2027 HOAN TAT!")
print("File da luu:", duong_dan)
print("====================================")

