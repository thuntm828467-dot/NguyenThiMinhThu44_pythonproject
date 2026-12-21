import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# Thông tin người tạo
HO_TEN = "Nguyễn Thị Minh Thư"
MSSV = "082308008467"

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# 1. Tạo bảng dữ liệu
tieude = ["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ"]
ds = [
    ["Nguyễn Thị Hồng Hoa", 8, 5, 2],
    ["Phan Thanh Hùng", 7, 6, 9],
    ["Nguyễn Thanh Mai", 6, 7, 8],
    ["Phan Minh Thư", 8, 9, 9],
    ["Trần Thanh Thủy", 8, 8, 8],
    ["Phan Ngọc Quang", 7, 6, 8],
    ["Đặng Võ Vy", 5, 8, 6],
    ["Huỳnh Anh Hân", 6, 7, 7],
    ["Lê Hoài Khang", 5, 9, 9],
    ["Võ Hoàng Duy", 8, 3, 4],
]
df = pd.DataFrame(ds, columns=tieude)

# 2. Tính điểm tổng kết: 20% chuyên cần + 30% giữa kỳ + 50% cuối kỳ
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]
).round(2)


# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 4. Tiêu đề và bảng điểm
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.subheader("Bảng điểm")
bang = df.copy()
bang.index = range(1, len(bang) + 1)  # STT bắt đầu từ 1
st.dataframe(bang.style.format({"Tổng kết": "{:.1f}"}), use_container_width=True)

# 5. Thống kê
cao_nhat = df.loc[df["Tổng kết"].idxmax()]
thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5.0).sum())

st.subheader("Thống kê")
cot1, cot2 = st.columns(2)
cot1.metric("Điểm trung bình của lớp", f"{df['Tổng kết'].mean():.2f}")
cot2.metric("Số sinh viên đạt (từ 5.0)", f"{so_dat}/{len(df)}")
st.success(f"Điểm cao nhất: {cao_nhat['Họ tên']} ({cao_nhat['Tổng kết']:.1f})")
st.error(f"Điểm thấp nhất: {thap_nhat['Họ tên']} ({thap_nhat['Tổng kết']:.1f})")

# 6. Chọn một sinh viên
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên", df["Họ tên"])
sv = df[df["Họ tên"] == ten].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", int(sv["Chuyên cần"]))
c2.metric("Giữa kỳ", int(sv["Giữa kỳ"]))
c3.metric("Cuối kỳ", int(sv["Cuối kỳ"]))
c4.metric("Điểm tổng kết", f"{sv['Tổng kết']:.1f}")
c5.metric("Xếp loại", sv["Xếp loại"])

# 7. Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(9, 5.5))
cot = ax.barh(df["Họ tên"], df["Tổng kết"], color="#4A90D9")
ax.bar_label(cot, fmt="%.1f", padding=3)
ax.invert_yaxis()  # sinh viên đầu tiên nằm trên cùng
ax.set_xlim(0, 10.5)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_title("Điểm tổng kết của 10 sinh viên")
fig.tight_layout()
st.pyplot(fig)

# 8. Chân trang
st.divider()
st.caption(f"Người tạo: {HO_TEN} | MSSV: {MSSV}")
