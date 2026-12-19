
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
# 3. DOC CAC MO HINH DA HUAN LUYEN
# ==========================================

models = joblib.load("models/cac_mo_hinh.pkl")

# Chon mo hinh tot nhat
model_rom = models["Linear Regression"]
model_trau = models["Gradient Boosting"]

# ==========================================
# 4. CHUAN BI DU LIEU DAU VAO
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

X = df[cot_dau_vao].copy()

# ==========================================
# 5. DU BAO KHOI LUONG PHU PHAM
# ==========================================

# Linear Regression du bao rom ra
pred_rom = model_rom.predict(X)

# Gradient Boosting du bao trau
pred_trau = model_trau.predict(X)

# Lay cot du bao tuong ung
df["Rom_ra_du_bao"] = pred_rom[:, 0]
df["Trau_du_bao"] = pred_trau[:, 1]

# Khong cho phep gia tri am
df["Rom_ra_du_bao"] = df["Rom_ra_du_bao"].clip(lower=0)
df["Trau_du_bao"] = df["Trau_du_bao"].clip(lower=0)

# ==========================================
# 6. TINH TONG PHU PHAM
# ==========================================

df["Tong_phu_pham_du_bao"] = (
    df["Rom_ra_du_bao"] + df["Trau_du_bao"]
)

# Lam tron ket qua
cot_ket_qua = [
    "Rom_ra_du_bao",
    "Trau_du_bao",
    "Tong_phu_pham_du_bao"
]

df[cot_ket_qua] = df[cot_ket_qua].round(2)

# ==========================================
# 7. TONG HOP THEO XA
# ==========================================

tong_hop_xa = df.groupby("Xa")[
    cot_ket_qua
].sum().reset_index()

tong_hop_xa[cot_ket_qua] = tong_hop_xa[cot_ket_qua].round(2)

# ==========================================
# 8. TONG HOP THEO NAM
# ==========================================

tong_hop_nam = df.groupby("Nam")[
    cot_ket_qua
].sum().reset_index()

tong_hop_nam[cot_ket_qua] = tong_hop_nam[cot_ket_qua].round(2)

# ==========================================
# 9. LUU KET QUA
# ==========================================

df.to_excel(
    "results/du_bao_chi_tiet.xlsx",
    index=False
)

tong_hop_xa.to_excel(
    "results/tong_hop_theo_xa.xlsx",
    index=False
)

tong_hop_nam.to_excel(
    "results/tong_hop_theo_nam.xlsx",
    index=False
)

# ==========================================
# 10. HIEN THI KET QUA
# ==========================================

print("\n===== KET QUA DU BAO PHU PHAM =====")
print(df.head(10).to_string(index=False))

print("\n===== TONG HOP THEO XA =====")
print(tong_hop_xa.to_string(index=False))

print("\n===== TONG HOP THEO NAM =====")
print(tong_hop_nam.to_string(index=False))

print("\n===== TONG KHOI LUONG PHU PHAM =====")
print(df[cot_ket_qua].sum().round(2))

print("\n======================================")
print("DU BAO HOAN TAT!")
print("Ket qua da duoc luu trong thu muc results/")
print("======================================")
