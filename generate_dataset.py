#!/usr/bin/env python3
"""สร้างชุดข้อมูลยอดขายตัวอย่างสำหรับ Workshop "Data Storytelling ด้วย AI"

ตั้งใจให้ข้อมูล "รกแบบสมจริง" (วันที่หลายรูปแบบ, ชื่อสินค้าสะกดไม่ตรงกัน,
ค่าว่าง, แถวซ้ำ) เพื่อให้เห็นว่า Claude รับมือข้อมูลดิบได้จริง
และฝังเรื่องราวไว้ให้ AI ค้นเจอ:
  1. ช่องทาง Online โตต่อเนื่อง แซง Store ช่วงต้นปี 2026
  2. สาขาเชียงใหม่ยอดตกตั้งแต่ Q4 2025 (คู่แข่งเปิดห้างใหม่)
  3. โปรโมชัน 11.11 (Nov 2025) ทำยอด Beauty พุ่งเป็นพิเศษ
  4. หมวด Home & Living กำไรต่อชิ้นสูงสุดแต่ยอดขายนิ่ง

รันซ้ำได้ผลเหมือนเดิม (fixed seed) — ใช้แค่ standard library
"""

import csv
import random
from datetime import date, timedelta

random.seed(20260819)  # วันที่ Live Webinar

OUT = "sales_data.csv"

BRANCHES = ["Bangkok - Siam", "Bangkok - Ladprao", "Chiang Mai", "Khon Kaen", "Hat Yai"]

# (หมวด, [ชื่อสินค้า], ราคาต่อชิ้น(ต่ำ,สูง), ต้นทุนสัดส่วน)
CATALOG = [
    ("Beauty", ["Vitamin C Serum", "Sunscreen SPF50", "Lip Tint", "Facial Foam"], (190, 890), 0.55),
    ("Fashion", ["Cotton T-Shirt", "Denim Jeans", "Sneakers", "Tote Bag"], (290, 1590), 0.60),
    ("Electronics", ["Wireless Earbuds", "Power Bank 20000mAh", "Smart Watch", "Bluetooth Speaker"], (490, 2990), 0.72),
    ("Home & Living", ["Aroma Diffuser", "Memory Foam Pillow", "Ceramic Mug Set", "LED Desk Lamp"], (250, 1290), 0.45),
    ("Food & Beverage", ["Drip Coffee Set", "Granola 500g", "Herbal Tea Box", "Dark Chocolate 70%"], (120, 590), 0.65),
]

CHANNELS = ["Online", "Store"]
SEGMENTS = ["New", "Returning", "Member"]

# ความรกแบบตั้งใจ
MESSY_NAME = {
    "Vitamin C Serum": ["Vitamin C Serum", "vitamin c serum", "Vit C Serum "],
    "Wireless Earbuds": ["Wireless Earbuds", "Wireless Earbud", "หูฟังไร้สาย Wireless Earbuds"],
    "Cotton T-Shirt": ["Cotton T-Shirt", "Cotton Tshirt", "COTTON T-SHIRT"],
}

DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%b-%y"]


def month_weight(d: date, branch: str, channel: str, category: str) -> float:
    """น้ำหนักยอดขายตามเดือน/สาขา/ช่องทาง เพื่อฝังเรื่องราวในข้อมูล"""
    months_since_start = (d.year - 2025) * 12 + (d.month - 1)
    w = 1.0
    # เทรนด์รวมโตช้า ๆ
    w *= 1.0 + 0.015 * months_since_start
    # เรื่องที่ 1: Online โตแรง, Store แผ่ว
    if channel == "Online":
        w *= 0.75 + 0.045 * months_since_start
    else:
        w *= 1.10 - 0.012 * months_since_start
    # เรื่องที่ 2: เชียงใหม่ตกตั้งแต่ Oct 2025
    if branch == "Chiang Mai" and d >= date(2025, 10, 1):
        w *= 0.55
    # เรื่องที่ 3: 11.11 ดัน Beauty
    if d.year == 2025 and d.month == 11:
        w *= 1.25
        if category == "Beauty":
            w *= 2.0
    # ฤดูกาลปลายปี
    if d.month == 12:
        w *= 1.3
    # เรื่องที่ 4: Home & Living นิ่ง
    if category == "Home & Living":
        w = 1.0 + 0.1 * (w - 1.0)
    return w


def main() -> None:
    start, end = date(2025, 1, 1), date(2026, 7, 31)
    rows = []
    order_no = 10001
    d = start
    while d <= end:
        n_orders = random.randint(4, 9)
        for _ in range(n_orders):
            category, products, (lo, hi), cost_ratio = random.choice(CATALOG)
            product = random.choice(products)
            branch = random.choice(BRANCHES)
            channel = random.choices(CHANNELS, weights=[45, 55])[0]
            w = month_weight(d, branch, channel, category)
            units = max(1, round(random.randint(1, 6) * w))
            unit_price = round(random.uniform(lo, hi) / 10) * 10
            product_out = random.choice(MESSY_NAME.get(product, [product]))
            fmt = random.choices(DATE_FORMATS, weights=[70, 20, 10])[0]
            segment = random.choice(SEGMENTS)
            if random.random() < 0.03:  # ค่าว่างบางแถว
                segment = ""
            rows.append({
                "order_id": f"ORD-{order_no}",
                "order_date": d.strftime(fmt),
                "branch": branch,
                "channel": channel,
                "product_category": category,
                "product_name": product_out,
                "units": units,
                "unit_price_thb": unit_price,
                "total_thb": units * unit_price,
                "cost_thb": round(units * unit_price * cost_ratio),
                "customer_segment": segment,
            })
            order_no += 1
        d += timedelta(days=1)

    # แถวซ้ำแบบตั้งใจ ~10 แถว
    for r in random.sample(rows, 10):
        rows.append(dict(r))

    random.shuffle(rows)
    rows.sort(key=lambda r: r["order_id"])

    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    total = sum(r["total_thb"] for r in rows)
    print(f"เขียน {OUT}: {len(rows):,} แถว | ยอดขายรวม {total:,.0f} บาท")


if __name__ == "__main__":
    main()
