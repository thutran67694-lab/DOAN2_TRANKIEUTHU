
import streamlit as st
import pandas as pd
import numpy as np
import math
from pathlib import Path

# ==========================================
# 1. CAU HINH GIAO DIEN
# ==========================================

st.set_page_config(
    page_title="Du bao phu pham nong nghiep",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 DU BAO PHU PHAM NONG NGHIEP")
st.subheader(
    "Ứng dụng học máy dự báo khối lượng phụ phẩm "
    "và lập phương án vận chuyển năm 2027"
)

st.divider()

# ==========================================
# 2. KIEM TRA FILE DU LIEU
# ==========================================

file_du_bao = Path("results/du_bao_2027.xlsx")

if not file_du_bao.exists():
    st.error(
        "Không tìm thấy file dự báo. "
        "Hãy chạy du_bao_2027.py trước!"
    )
    st.stop()

df = pd.read_excel(
    file_du_bao,
    sheet_name="Du bao chi tiet"
)

# Tinh tong khoi luong phu pham
df["Tong_phu_pham"] = df["Rom_ra"] + df["Trau"]

# ==========================================
# 3. THANH BEN
# ==========================================

st.sidebar.header("⚙️ Cấu hình vận chuyển")

suc_chua_xe = st.sidebar.number_input(
    "Sức chứa xe (tấn/chuyến)",
    min_value=1.0,
    max_value=30.0,
    value=5.0,
    step=1.0
)

st.sidebar.info(
    "Bạn có thể thay đổi sức chứa xe "
    "để tính lại số chuyến vận chuyển."
)

# ==========================================
# 4. TINH SO CHUYEN XE
# ==========================================

ke_hoach = df.groupby(
    ["Xa", "Thang"],
    as_index=False
).agg({
    "Rom_ra": "sum",
    "Trau": "sum",
    "Tong_phu_pham": "sum"
})

ke_hoach["So_chuyen_xe"] = np.ceil(
    ke_hoach["Tong_phu_pham"] / suc_chua_xe
).astype(int)

# ==========================================
# 5. CAC CHI SO TONG QUAN
# ==========================================

tong_rom = df["Rom_ra"].sum()
tong_trau = df["Trau"].sum()
tong_phu_pham = df["Tong_phu_pham"].sum()
tong_chuyen = ke_hoach["So_chuyen_xe"].sum()

st.header("1. Tổng quan dự báo năm 2027")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Tổng rơm rạ",
    f"{tong_rom:,.2f}"
)

col2.metric(
    "Tổng trấu",
    f"{tong_trau:,.2f}"
)

col3.metric(
    "Tổng phụ phẩm",
    f"{tong_phu_pham:,.2f}"
)

col4.metric(
    "Tổng chuyến xe",
    f"{tong_chuyen:,}"
)

st.caption(
    "Đơn vị khối lượng theo dữ liệu gốc. "
    "Số chuyến xe được tính theo tải trọng đang chọn."
)

st.divider()

# ==========================================
# 6. DU LIEU THEO XA
# ==========================================

st.header("2. Thống kê phụ phẩm theo xã")

tong_hop_xa = df.groupby(
    "Xa",
    as_index=False
).agg({
    "Rom_ra": "sum",
    "Trau": "sum",
    "Tong_phu_pham": "sum"
})

chuyen_xa = ke_hoach.groupby(
    "Xa",
    as_index=False
)["So_chuyen_xe"].sum()

tong_hop_xa = tong_hop_xa.merge(
    chuyen_xa,
    on="Xa"
)

st.dataframe(
    tong_hop_xa.round(2),
    use_container_width=True,
    hide_index=True
)

st.bar_chart(
    tong_hop_xa.set_index("Xa")[
        ["Rom_ra", "Trau"]
    ]
)

st.divider()

# ==========================================
# 7. DU LIEU THEO THANG
# ==========================================

st.header("3. Thống kê phụ phẩm theo tháng")

tong_hop_thang = df.groupby(
    "Thang",
    as_index=False
).agg({
    "Rom_ra": "sum",
    "Trau": "sum",
    "Tong_phu_pham": "sum"
})

st.line_chart(
    tong_hop_thang.set_index("Thang")[
        ["Rom_ra", "Trau", "Tong_phu_pham"]
    ]
)

st.dataframe(
    tong_hop_thang.round(2),
    use_container_width=True,
    hide_index=True
)

st.divider()

# ==========================================
# 8. PHUONG AN VAN CHUYEN
# ==========================================

st.header("4. Phương án vận chuyển")

st.write(
    f"Sức chứa xe đang chọn: **{suc_chua_xe} tấn/chuyến**"
)

st.dataframe(
    ke_hoach.round(2),
    use_container_width=True,
    hide_index=True
)

st.subheader("Số chuyến xe theo xã")

st.bar_chart(
    chuyen_xa.set_index("Xa")
)

st.subheader("Số chuyến xe theo tháng")

chuyen_thang = ke_hoach.groupby(
    "Thang",
    as_index=False
)["So_chuyen_xe"].sum()

st.bar_chart(
    chuyen_thang.set_index("Thang")
)

st.divider()

# ==========================================
# 9. CHON XA DE XEM CHI TIET
# ==========================================

st.header("5. Tra cứu chi tiết theo xã")

danh_sach_xa = sorted(df["Xa"].unique())

xa_duoc_chon = st.selectbox(
    "Chọn xã:",
    danh_sach_xa
)

du_lieu_xa = ke_hoach[
    ke_hoach["Xa"] == xa_duoc_chon
]

st.write(f"### Kết quả của {xa_duoc_chon}")

st.dataframe(
    du_lieu_xa.round(2),
    use_container_width=True,
    hide_index=True
)

st.metric(
    "Tổng số chuyến xe của xã",
    f"{du_lieu_xa['So_chuyen_xe'].sum():,}"
)

# ==========================================
# 9.5. DANH GIA VA SO SANH MO HINH
# ==========================================

st.header("6. Đánh giá và so sánh các mô hình học máy")

# Doc ket qua danh gia mo hinh
file_danh_gia = Path("results/so_sanh_mo_hinh.csv")

if file_danh_gia.exists():

    danh_gia = pd.read_csv(file_danh_gia)

    st.write("### Bảng kết quả đánh giá")

    st.dataframe(
        danh_gia.round(4),
        use_container_width=True,
        hide_index=True
    )

    # Chon loai phu pham
    loai_phu_pham = st.selectbox(
        "Chọn loại phụ phẩm để so sánh:",
        ["Rom_ra", "Trau"],
        format_func=lambda x: (
            "Rơm rạ" if x == "Rom_ra" else "Trấu"
        )
    )

    du_lieu_so_sanh = danh_gia[
        danh_gia["Phu_pham"] == loai_phu_pham
    ].copy()

    # Bieu do MAE va RMSE
    st.write("### So sánh MAE và RMSE")

    bieu_do_loi = du_lieu_so_sanh.set_index(
        "Mo_hinh"
    )[["MAE", "RMSE"]]

    st.bar_chart(bieu_do_loi)

    # Bieu do R2
    st.write("### So sánh hệ số R²")

    bieu_do_r2 = du_lieu_so_sanh.set_index(
        "Mo_hinh"
    )[["R2"]]

    st.bar_chart(bieu_do_r2)

    # Tim mo hinh tot nhat theo R2
    mo_hinh_tot_nhat = du_lieu_so_sanh.loc[
        du_lieu_so_sanh["R2"].idxmax()
    ]

    st.success(
        f"Mô hình có R² cao nhất cho "
        f"{'rơm rạ' if loai_phu_pham == 'Rom_ra' else 'trấu'}: "
        f"{mo_hinh_tot_nhat['Mo_hinh']} "
        f"(R² = {mo_hinh_tot_nhat['R2']:.4f})"
    )

else:
    st.warning("Chưa tìm thấy file đánh giá mô hình!")

# ==========================================
# 10. TAI FILE EXCEL
# ==========================================

st.header("6. Xuất kết quả Excel")

# Tao file Excel trong bo nho
import io

buffer = io.BytesIO()

with pd.ExcelWriter(
    buffer,
    engine="openpyxl"
) as writer:

    df.to_excel(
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

    ke_hoach.to_excel(
        writer,
        sheet_name="Ke hoach van chuyen",
        index=False
    )

st.download_button(
    label="📥 Tải kết quả dự báo và vận chuyển",
    data=buffer.getvalue(),
    file_name="ket_qua_do_an_2_2027.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

st.divider()

st.success(
    "Ứng dụng dự báo phụ phẩm và lập phương án "
    "vận chuyển đã sẵn sàng!"
)

st.caption(
    "Đồ án 2 - Dự báo khối lượng phụ phẩm nông nghiệp "
    "bằng học máy để lập phương án vận chuyển cho hợp tác xã."
)

