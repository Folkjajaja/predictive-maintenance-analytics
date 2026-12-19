import pandas as pd 

# 1. โหลดไฟล์ CSV (ปรับชื่อไฟล์ให้ตรงกับไฟล์ที่โหลดมานะครับ)
df = pd.read_csv("data/predictive_maintenance.csv")

# 2. ดูหน้าตาข้อมูล 5 แถวแรก
print("=== 5 แถวแรกของข้อมูล ===")
print(df.head())

# 3. ดูขนาดของข้อมูล (จำนวนแถว, จำนวนคอลัมน์) และเช็กค่าว่าง
print("\n=== ข้อมูลทั่วไปและค่าว่าง ===")
print(df.info())

# 4. นับจำนวนเครื่องจักรที่ปกติ (0) vs พัง (1)
print("\n=== สรุปจำนวนเครื่องจักรพัง (Machine failure) ===")
print(df["Machine failure"].value_counts())

# 5. นับสาเหตุของการพังแยกตามประเภท
failure_cols = ["TWF", "HDF", "PWF", "OSF", "RNF"]
print("\n=== จำนวนการพังแยกตามสาเหตุ ===")
print(df[failure_cols].sum)