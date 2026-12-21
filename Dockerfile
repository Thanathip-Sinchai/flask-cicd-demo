
# เลือก Python 3.14 รุ่น Slim เป็นระบบพื้นฐานของ Container
FROM python:3.14-slim

# กำหนดโฟลเดอร์ทำงานภายใน Container ชื่อ /app
WORKDIR /app

# ป้องกัน Python สร้างไฟล์ Cache .pyc ที่ไม่จำเป็น
ENV PYTHONDONTWRITEBYTECODE=1

# ทำให้ Python แสดง Log ออกมาทันที ไม่ต้องรอ Buffer
ENV PYTHONUNBUFFERED=1

# คัดลอกไฟล์ requirements.txt จากโปรเจกต์เข้า Container
COPY requirements.txt .

# ติดตั้ง Library ที่เว็บไซต์ต้องใช้ เช่น Flask
RUN pip install --no-cache-dir -r requirements.txt

# คัดลอกไฟล์ app.py เข้าไปใน Container
COPY app.py .

# ระบุว่าเว็บไซต์ใช้ Port 5000
EXPOSE 5000

# สั่งให้ Python เปิดเว็บไซต์เมื่อ Container เริ่มทำงาน
CMD ["python", "app.py"]
