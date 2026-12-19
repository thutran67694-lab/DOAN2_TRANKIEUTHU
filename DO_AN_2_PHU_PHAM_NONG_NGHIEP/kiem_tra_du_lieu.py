import pandas as pd

print("BAT DAU KIEM TRA DU LIEU...")

# Đọc dữ liệu
df = pd.read_csv("data/du_lieu_phu_pham.csv")

print("\n===== THONG TIN DU LIEU =====")

# Kích thước dữ liệu
print("\nKich thuoc:")
print(df.shape)

# Các năm
print("\nCac nam:")
print(sorted(df["Nam"].unique()))

# Các xã
print("\nCac xa:")
print(sorted(df["Xa"].unique()))

# Các tháng
print("\nCac thang:")
print(sorted(df["Thang"].unique()))

# Giá trị thiếu
print("\nGia tri thieu:")
print(df.isnull().sum())

# Dữ liệu trùng
print("\nSo dong trung:")
print(df.duplicated().sum())

# Tên cột
print("\nTen cac cot:")
print(df.columns.tolist())

print("\n===== KIEM TRA HOAN TAT =====")