
import pandas as pd
import numpy as np
from pathlib import Path

# 1. Cố định kết quả ngẫu nhiên
np.random.seed(42)

# 2. Tạo thư mục lưu dữ liệu
Path("data").mkdir(exist_ok=True)

# 3. Danh sách xã mô phỏng
danh_sach_xa = [
    "Xa_A", "Xa_B", "Xa_C", "Xa_D",
    "Xa_E", "Xa_F", "Xa_G", "Xa_H"
]

# 4. Danh sách năm
danh_sach_nam = range(2018, 2027)

# 5. Tạo dữ liệu
du_lieu = []

for nam in danh_sach_nam:
    for xa in danh_sach_xa:

        # Diện tích gieo trồng (ha)
        dien_tich = np.random.uniform(300, 1200)

        # Năng suất lúa (tấn/ha)
        nang_suat = np.random.uniform(5, 7)

        # Sản lượng lúa
        san_luong = dien_tich * nang_suat

        # Tỷ lệ rơm rạ
        ty_le_rom = np.random.uniform(0.8, 1.0)

        # Tỷ lệ trấu
        ty_le_trau = np.random.uniform(0.18, 0.22)

        # Khối lượng phụ phẩm
        rom_ra = san_luong * ty_le_rom
        trau = san_luong * ty_le_trau

        du_lieu.append({
            "Xa": xa,
            "Nam": nam,
            "Dien_tich": round(dien_tich, 2),
            "Nang_suat": round(nang_suat, 2),
            "San_luong": round(san_luong, 2),
            "Rom_ra": round(rom_ra, 2),
            "Trau": round(trau, 2)
        })

# 6. Chuyển thành DataFrame
df = pd.DataFrame(du_lieu)

# 7. Lưu file CSV
df.to_csv(
    "data/du_lieu_phu_pham.csv",
    index=False,
    encoding="utf-8-sig"
)

# 8. Hiển thị kết quả
print("ĐÃ TẠO DỮ LIỆU THÀNH CÔNG!")
print("Số dòng dữ liệu:", len(df))
print(df.head(10))

print("\nThống kê mô tả:")
print(df.describe())
