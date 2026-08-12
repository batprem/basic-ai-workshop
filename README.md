# FutureSkill Workshop · Data Storytelling ด้วย AI

ไฟล์ประกอบ Workshop สำหรับ Webinar **"Data Storytelling ด้วย AI: จากตัวเลขดิบสู่ Dashboard ที่ผู้บริหารเข้าใจ"**
โดยเพจ Data Karate × FutureSkill · Live 19 สิงหาคม 2026

## ไฟล์ในชุดนี้

| ไฟล์ | คำอธิบาย |
|---|---|
| `sales_data.csv` | ข้อมูลยอดขายตัวอย่าง 3,700+ แถว (ม.ค. 2025 – ก.ค. 2026) — รกแบบตั้งใจ เพื่อใช้ฝึกกับ Claude |
| `prompt-pack.md` | Prompt Starter Pack: สูตรสั่งงาน 5 องค์ประกอบ + คำสั่งพร้อมคัดลอกทั้ง 5 ขั้น |
| `generate_dataset.py` | สคริปต์สร้างชุดข้อมูลใหม่ (Python standard library, fixed seed) |

## วิธีใช้

1. อัปโหลด `sales_data.csv` เข้า [Claude](https://claude.ai)
2. คัดลอกคำสั่งจาก `prompt-pack.md` ทีละขั้น — เริ่มจาก Prompt 1 (ขอ Insight) ไปจนถึง Prompt 5 (ตรวจสอบตัวเลข)
3. อยากได้ข้อมูลชุดใหม่: `python3 generate_dataset.py` (แก้ค่า seed ในไฟล์ได้)

## ข้อควรระวัง

- ตรวจสอบตัวเลขที่ AI สรุปกับต้นฉบับเสมอ ก่อนนำไปใช้จริง
- อย่าอัปโหลดข้อมูลลับหรือข้อมูลส่วนบุคคลของบริษัท — ใช้ข้อมูลตัวอย่างชุดนี้ฝึกแทนได้
