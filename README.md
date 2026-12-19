# Predictive Maintenance Analytics Project

**Live Dashboard:** [คลิกเพื่อดู Dashboard](https://predictive-maintenance-analytics.streamlit.app/)

## Key Insights
- **ภาพรวม:** จากข้อมูลทั้งหมด 10,000 รายการ พบเครื่องจักรพัง 339 ครั้ง (3.39%)
- **แยกตามเกรดสินค้า (Type):** เกรด L มีอัตราการพังสูงสุด (3.92%) เกรด M มีอัตราการพังสูงสุด (2.77%) เกรด H มีอัตราการพังสูงสุด (2.09%)
- **สาเหตุหลัก:** พังจาก Heat_dissipation_failure มากที่สุด (115 ครั้ง)
- **ค่าเซนเซอร์ตอนพัง vs ปกติ:** 

0(ปกติ): avg_air_temp = 299.97 , avg_process_temp = 310.00 , avg_rpm = 1540.26 , avg_torque = 39.63 , avg_tool_wear = 106.69

1(พัง): avg_air_temp = 300.89 , avg_process_temp = 310.29 , avg_rpm = 1496.49 , avg_torque = 50.17 , avg_tool_wear = 143.78


