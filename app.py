import streamlit as st
import pandas as pd


# ============================================================
# CẤU HÌNH TRANG
# ============================================================

st.set_page_config(
    page_title="Kế hoạch trả nợ",
    page_icon="🏦",
    layout="wide"
)


# ============================================================
# TIÊU ĐỀ
# ============================================================

st.title("🏦 LẬP KẾ HOẠCH TRẢ NỢ VAY NGÂN HÀNG")
st.markdown(
    "Phương thức: **Trả gốc đều hàng tháng – Lãi tính trên dư nợ thực tế**"
)

st.divider()


# ============================================================
# NHẬP THÔNG TIN KHOẢN VAY
# ============================================================

st.subheader("📋 Thông tin khoản vay")

col1, col2, col3 = st.columns(3)

with col1:
    so_tien_vay = st.number_input(
        "Số tiền khách hàng vay (triệu đồng)",
        min_value=1.0,
        value=1000.0,
        step=10.0
    )

with col2:
    thoi_gian_vay = st.number_input(
        "Thời gian vay (tháng)",
        min_value=1,
        value=60,
        step=1
    )

with col3:
    lai_suat_uu_dai = st.number_input(
        "Lãi suất ưu đãi (%/năm)",
        min_value=0.0,
        value=8.0,
        step=0.1,
        format="%.2f"
    )

col4, col5 = st.columns(2)

with col4:
    thoi_gian_uu_dai = st.number_input(
        "Thời gian áp dụng lãi suất ưu đãi (tháng)",
        min_value=0,
        value=12,
        step=1
    )

with col5:
    lai_suat_tha_noi = st.number_input(
        "Lãi suất thả nổi (%/năm)",
        min_value=0.0,
        value=11.0,
        step=0.1,
        format="%.2f"
    )


# ============================================================
# KIỂM TRA DỮ LIỆU
# ============================================================

if thoi_gian_uu_dai > thoi_gian_vay:
    st.error(
        "⚠️ Thời gian ưu đãi không được lớn hơn thời gian vay."
    )
    st.stop()


# ============================================================
# NÚT TÍNH TOÁN
# ============================================================

st.divider()

if st.button(
    "🧮 TÍNH KẾ HOẠCH TRẢ NỢ",
    type="primary",
    use_container_width=True
):

    # --------------------------------------------------------
    # TÍNH GỐC HÀNG THÁNG
    # --------------------------------------------------------

    goc_hang_thang = so_tien_vay / thoi_gian_vay

    # --------------------------------------------------------
    # LẬP BẢNG KẾ HOẠCH TRẢ NỢ
    # --------------------------------------------------------

    danh_sach = []

    du_no_dau_ky = so_tien_vay

    for thang in range(1, thoi_gian_vay + 1):

        # Xác định lãi suất áp dụng
        if thang <= thoi_gian_uu_dai:
            lai_suat_nam = lai_suat_uu_dai
            loai_lai_suat = "Ưu đãi"
        else:
            lai_suat_nam = lai_suat_tha_noi
            loai_lai_suat = "Thả nổi"

        # Lãi tháng tính trên dư nợ đầu kỳ
        tien_lai = du_no_dau_ky * (lai_suat_nam / 100) / 12

        # Tháng cuối cùng điều chỉnh để tổng gốc
        # chính xác bằng số tiền vay
        if thang == thoi_gian_vay:
            tien_goc = du_no_dau_ky
        else:
            tien_goc = goc_hang_thang

        # Tổng tiền phải trả
        tong_phai_tra = tien_goc + tien_lai

        # Dư nợ cuối kỳ
        du_no_cuoi_ky = du_no_dau_ky - tien_goc

        danh_sach.append({
            "Tháng": thang,
            "Dư nợ đầu kỳ": du_no_dau_ky,
            "Lãi suất (%/năm)": lai_suat_nam,
            "Loại lãi suất": loai_lai_suat,
            "Tiền gốc": tien_goc,
            "Tiền lãi": tien_lai,
            "Tổng phải trả": tong_phai_tra,
            "Dư nợ cuối kỳ": du_no_cuoi_ky
        })

        du_no_dau_ky = du_no_cuoi_ky

    # --------------------------------------------------------
    # TẠO DATAFRAME
    # --------------------------------------------------------

    df = pd.DataFrame(danh_sach)

    # Làm tròn số liệu
    cac_cot_tien = [
        "Dư nợ đầu kỳ",
        "Tiền gốc",
        "Tiền lãi",
        "Tổng phải trả",
        "Dư nợ cuối kỳ"
    ]

    for cot in cac_cot_tien:
        df[cot] = df[cot].round(2)

    # ========================================================
    # HIỂN THỊ TỔNG QUAN
    # ========================================================

    st.subheader("📊 Tổng quan khoản vay")

    tong_tien_goc = df["Tiền gốc"].sum()
    tong_tien_lai = df["Tiền lãi"].sum()
    tong_tien_phai_tra = df["Tổng phải trả"].sum()

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Số tiền vay",
            f"{so_tien_vay:,.2f} triệu"
        )

    with c2:
        st.metric(
            "Tổng tiền gốc",
            f"{tong_tien_goc:,.2f} triệu"
        )

    with c3:
        st.metric(
            "Tổng tiền lãi",
            f"{tong_tien_lai:,.2f} triệu"
        )

    with c4:
        st.metric(
            "Tổng phải trả",
            f"{tong_tien_phai_tra:,.2f} triệu"
        )

    # ========================================================
    # BẢNG KẾ HOẠCH TRẢ NỢ
    # ========================================================

    st.divider()

    st.subheader("📅 Bảng kế hoạch trả nợ")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Tháng": st.column_config.NumberColumn(
                "Tháng",
                format="%d"
            ),
            "Dư nợ đầu kỳ": st.column_config.NumberColumn(
                "Dư nợ đầu kỳ (triệu)",
                format="%,.2f"
            ),
            "Lãi suất (%/năm)": st.column_config.NumberColumn(
                "Lãi suất (%/năm)",
                format="%.2f"
            ),
            "Tiền gốc": st.column_config.NumberColumn(
                "Tiền gốc (triệu)",
                format="%,.2f"
            ),
            "Tiền lãi": st.column_config.NumberColumn(
                "Tiền lãi (triệu)",
                format="%,.2f"
            ),
            "Tổng phải trả": st.column_config.NumberColumn(
                "Tổng phải trả (triệu)",
                format="%,.2f"
            ),
            "Dư nợ cuối kỳ": st.column_config.NumberColumn(
                "Dư nợ cuối kỳ (triệu)",
                format="%,.2f"
            )
        }
    )

    # ========================================================
    # BIỂU ĐỒ
    # ========================================================

    st.divider()

    st.subheader("📈 Biểu đồ tiền gốc và tiền lãi hàng tháng")

    chart_data = df[
        ["Tháng", "Tiền gốc", "Tiền lãi"]
    ].set_index("Tháng")

    st.bar_chart(chart_data)

    # ========================================================
    # THÔNG TIN CHI TIẾT
    # ========================================================

    st.divider()

    st.subheader("📝 Thông tin tính toán")

    st.write(
        f"**Gốc phải trả hàng tháng:** "
        f"{goc_hang_thang:,.2f} triệu đồng"
    )

    st.write(
        f"**Thời gian áp dụng lãi suất ưu đãi:** "
        f"{thoi_gian_uu_dai} tháng"
    )

    st.write(
        f"**Thời gian áp dụng lãi suất thả nổi:** "
        f"{thoi_gian_vay - thoi_gian_uu_dai} tháng"
    )

    st.write(
        f"**Tổng tiền lãi phải trả:** "
        f"{tong_tien_lai:,.2f} triệu đồng"
    )

    st.write(
        f"**Tổng số tiền khách hàng phải trả:** "
        f"{tong_tien_phai_tra:,.2f} triệu đồng"
    )

