import pandas as pd 
from sqlalchemy import create_engine

# 1. โหลดไฟล์ CSV
df = pd.read_csv("data/predictive_maintenance.csv")

# 2. Clean เบื้องต้น: เปลี่ยนชื่อคอลัมน์ให้ตรงกับตารางใน MySQL
# (เช็กด้วยว่าใน CSV ของเราไม่มีคอลัมน์ UDI หรือ Product ID เกินมา ถ้ามีก็ลบทิ้งก่อน)
cols_to_drop = [col for col in ["UDI","Product ID"] if col in df.columns]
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

# 3. เชื่อมต่อ MySQL (ค่าเริ่มต้นของ XAMPP คือ user='root' และรหัสผ่านว่าง)
engine = create_engine(
    "mysql+pymysql://root:@localhost:3306/predictive_maintenance"
)

# 4. นำข้อมูลเข้าตาราง machine_logs
df.to_sql("machine_logs", con=engine, if_exists="append", index=False)

print(f"โหลดข้อมูลสำเร็จทั้งหมด {len(df)} แถว!")