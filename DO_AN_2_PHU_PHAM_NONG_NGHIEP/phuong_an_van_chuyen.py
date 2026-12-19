
import pandas as pd
import numpy as np
import math
from pathlib import Path

# ==========================================
# 1. TAO THU MUC KET QUA
# ==========================================

Path("results").mkdir(exist_ok=True)

# ==========================================
# 2. DOC DU BAO NAM 2027
# ==========================================

df = pd.read_excel("results/du_bao_2027.xlsx",
                   sheet_name="Du bao chi tiet")

print("Da doc du lieu du bao nam 2027!")

# ==========================================
# 3. CAU HINH XE VAN CHUYEN
# ==========================================

suc_chua_xe = 5  # Tan/chuyen (gia dinh)

# ==========================================
# 4. TINH TONG KHOI LUONG
# ==========================================

df["Tong_phu_pham"] = (
    df["Rom_ra"] + df["Trau"]
)

# ==========================================
# 5. LAP KE HOACH THEO XA VA THANG
# ==========================================

ke_hoach = df.groupby(
    ["Xa", "Thang"],
    as_index=False
).agg({
    "Rom_ra": "sum",
    "Trau": "sum",
    "Tong_phu_pham": "sum"
})

# Tinh so chuyen xe cho tung xa trong tung thang
ke_hoach["So_chuyen_xe"] = ke_hoach[
    "Tong_phu_pham"
].apply(
    lambda khoi_luong: math.ceil(
        khoi_luong / suc_chua_xe
    )
)

ke_hoach["Suc_chua_xe"] = suc_chua_xe

# ==========================================
# 6. TONG HOP THEO XA
# ==========================================

tong_hop_xa = ke_hoach.groupby(
    "Xa",
    as_index=False
).agg({
    "Rom_ra": "sum",
    "Trau": "sum",
    "Tong_phu_pham": "sum",
    "So_chuyen_xe": "sum"
})

# ==========================================
# 7. TONG HOP THEO THANG
# ==========================================

tong_hop_thang = ke_hoach.groupby(
    "Thang",
    as_index=False
).agg({
    "Rom_ra": "sum",
    "Trau": "sum",
    "Tong_phu_pham": "sum",
    "So_chuyen_xe": "sum"
})

# ==========================================
# 8. TINH TONG SO CHUYEN XE NAM 2027
# ==========================================

tong_khoi_luong = ke_hoach[
    "Tong_phu_pham"
].sum()

tong_so_chuyen = ke_hoach[
    "So_chuyen_xe"
].sum()

# ==========================================
# 9. XUAT FILE EXCEL
# ==========================================

duong_dan = "results/phuong_an_van_chuyen_2027.xlsx"

with pd.ExcelWriter(
    duong_dan,
    engine="openpyxl"
) as writer:

    ke_hoach.to_excel(
        writer,
        sheet_name="Ke hoach xa thang",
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
# 10. HIEN THI KET QUA
# ==========================================

print("\n===== KE HOACH VAN CHUYEN THEO XA =====")
print(tong_hop_xa.round(2).to_string(index=False))

print("\n===== KE HOACH VAN CHUYEN THEO THANG =====")
print(tong_hop_thang.round(2).to_string(index=False))

print("\n===== TONG KET NAM 2027 =====")
print("Tong khoi luong:", round(tong_khoi_luong, 2), "tan")
print("Suc chua xe:", suc_chua_xe, "tan/chuyen")
print("Tong so chuyen xe:", tong_so_chuyen)

print("\n======================================")
print("LAP PHUONG AN VAN CHUYEN THANH CONG!")
print("File:", duong_dan)
print("======================================")
