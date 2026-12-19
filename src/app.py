from pathlib import Path
import pandas as pd 
import plotly.express as px
import streamlit as st

# 1. ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="Predictive Maintenance DashBoard", layout="wide")
st.title("Predictive Maintenance Dashboard")
st.markdown("วิเคราะห์ข้อมูลเซนเซอร์และอัตราการเสียหายของเครื่องจักรในโรงงาน (AI4I 2020)")


# 2. โหลดข้อมูล (ใช้ cache เพื่อให้เว็บโหลดเร็ว)
@st.cache_data
def load_data():
    base_dir = Path(__file__).resolve().parent.parent
    csv_path = base_dir / "data" / "predictive_maintenance.csv"
    df = pd.read_csv(csv_path)

    # ลบคอลัมน์ ID ออกถ้ามี และเปลี่ยนชื่อคอลัมน์ให้อ่านง่าย
    cols_to_drop = [col for col in ["Uฏณ", "Product ID"] if col in df.columns]
    if cols_to_drop:
        df = df.drop(columns=cols_to_drop)

    df.columns = [
        "type",
        "air_temp_k",
        "process_temp_k",
        "rotational_speed_rpm",
        "torque_nm",
        "tool_wear_min",
        "machine_failure",
        "twf",
        "hdf",
        "pwf",
        "osf",
        "rnf"
    ]
    return df

df = load_data()


# 3. ตัวกรองด้านข้าง (Sidebar Filter)
st.sidebar.header("ตัวกรองข้อมูล")
selected_types = st.sidebar.multiselect(
    "เลือกประเภทสินค้า (Type)",
    options=sorted(df["type"].unique()),
    default=sorted(df["type"].unique()),
)
filtered_df = df[df["type"].isin(selected_types)]


# 4. แสดงตัวเลขภาพรวม (KPI Metrics)
total_records = len(filtered_df)
total_failures = int(filtered_df["machine_failure"].sum())
failure_rate = (
    (total_failures / total_records * 100) if total_records > 0 else 0
)

col1, col2, col3 = st.columns(3)
col1.metric("จำนวนข้อมูลทั้งหมด", f"{total_records:,} รายการ")
col2.metric("จำนวนเครื่องจักรพัง", f"{total_failures:,} ครั้ง")
col3.metric("อัตราการพัง (Failure Rate)", f"{failure_rate:.2f}%")

st.divider()


# 5. กราฟสรุปผล 2 คอลัมน์
left_col, right_col = st.columns(2)

with left_col:
    st.subheader("อัตราการพังแยกตามประเภทสินค้า (Type)")
    type_summary = (
        filtered_df.groupby("type")["machine_failure"]
        .agg(["count", "sum"])
        .reset_index()
    )
    type_summary["failure_rate_pct"] = (
        type_summary["sum"] / type_summary["count"] * 100
    ).round(2)
    fig_type = px.bar(
        type_summary,
        x="type",
        y="failure_rate_pct",
        text="failure_rate_pct",
        labels={"type": "ประเภทสินค้า", "failure_rate_pct": "อัตราการพัง (%)"},
        color="type"
    )
    fig_type.update_traces(texttemplate="%{text}%", textposition="outside")
    st.plotly_chart(fig_type, use_container_width=True)

with right_col:
    st.subheader("สาเหตุการพัง (Failure Modes)")
    failure_cols = ["twf", "hdf", "pwf", "osf", "rnf"]
    failure_counts = filtered_df[failure_cols].sum().reset_index()
    failure_counts.columns = ["failure_mode", "count"]
    failure_counts["failure_mode"] = failure_counts["failure_mode"].str.upper()

    fig_mode = px.bar(
        failure_counts,
        x="failure_mode",
        y="count",
        text="count",
        labels={"failure_mode": "สาเหตุ", "count": "จำนวนครั้ง"},
        color="failure_mode"
    )
    fig_mode.update_traces(textposition="outside")
    st.plotly_chart(fig_mode, use_container_width=True)


# 6. กราฟกระจายดูความสัมพันธ์ระหว่าง Torque กับ Rotational Speed
st.subheader("ความสัมพันธ์ระหว่าง Torque และ Rotational Speed (สีส้ม = พัง)")
filtered_df_plot = filtered_df.copy()
filtered_df_plot["status"] = filtered_df_plot["machine_failure"].map(
    {0: "Normal", 1: "Failure"}
)
fig_scatter = px.scatter(
    filtered_df_plot,
    x="rotational_speed_rpm",
    y="torque_nm",
    color="status",
    color_discrete_map={"Normal": "#1f77b4", "Failure": "#ff7f0e"},
    opacity=0.6,
    labels={
        "rotational_speed_rpm": "Rotational Speed (rpm)",
        "torque_nm": "Torque (Nm)",
    },
)
st.plotly_chart(fig_scatter, use_container_width=True)
