
import os
import sys
import subprocess

# ============================================================
# 1. XAC DINH THU MUC DU AN
# ============================================================

THU_MUC_GOC = os.path.dirname(os.path.abspath(__file__))
os.chdir(THU_MUC_GOC)

# ============================================================
# 2. DANH SACH CAC CHUONG TRINH CAN CHAY
# ============================================================

danh_sach_file = [
    "tao_du_lieu.py",
    "phan_tich_du_lieu.py",
    "huan_luyen_mo_hinh.py",
    "du_bao.py",
    "van_chuyen.py",
    "toi_uu_so_xe.py",
    "chi_phi_thue_xe.py",
    "lich_van_chuyen.py"
]

# ============================================================
# 3. TAO CAC THU MUC LUU KET QUA
# ============================================================

for thu_muc in ["data", "models", "results", "charts"]:
    os.makedirs(thu_muc, exist_ok=True)

# ============================================================
# 4. CHAY TOAN BO DO AN
# ============================================================

print("=" * 65, flush=True)
print("DO AN 2: DU BAO PHU PHAM NONG NGHIEP", flush=True)
print("=" * 65, flush=True)

for i, ten_file in enumerate(danh_sach_file, start=1):

    print("\n" + "=" * 65, flush=True)
    print(f"BUOC {i}: DANG CHAY {ten_file}", flush=True)
    print("=" * 65, flush=True)

    if not os.path.exists(ten_file):
        print(f"KHONG TIM THAY FILE: {ten_file}", flush=True)
        sys.exit(1)

    try:
        subprocess.run(
            [sys.executable, ten_file],
            check=True
        )

        print(f"HOAN THANH: {ten_file}", flush=True)

    except subprocess.CalledProcessError:
        print(f"CHUONG TRINH BI LOI: {ten_file}", flush=True)
        sys.exit(1)

# ============================================================
# 5. THONG BAO HOAN THANH
# ============================================================

print("\n" + "=" * 65, flush=True)
print("DA HOAN THANH TOAN BO DO AN!", flush=True)
print("KET QUA DUOC LUU TRONG DATA, MODELS, RESULTS VA CHARTS", flush=True)
print("=" * 65, flush=True)
