
# นำเข้า unittest สำหรับสร้างระบบทดสอบอัตโนมัติ
import unittest

# นำเข้า Flask Application จากไฟล์ app.py
from app import app


# สร้างคลาสสำหรับทดสอบ Flask Application
class FlaskAppTest(unittest.TestCase):

    # เตรียมเครื่องมือสำหรับทดสอบก่อนเริ่มแต่ละ Test
    def setUp(self):

        # สร้าง Test Client เพื่อจำลองการเข้าใช้งานเว็บไซต์
        self.client = app.test_client()

    # ทดสอบหน้าแรกของเว็บไซต์
    def test_home_page(self):

        # จำลองการเปิดหน้าเว็บไซต์ /
        response = self.client.get("/")

        # ตรวจสอบว่าเว็บไซต์ตอบกลับ HTTP 200
        self.assertEqual(response.status_code, 200)

        # ตรวจสอบว่ามีข้อความ Hello DevOps!
        self.assertIn(b"Hello Gus CI/CD Deployment!", response.data)

    # ทดสอบข้อความแสดงเวอร์ชันบนเว็บไซต์
    def test_home_version(self):

        # เปิดหน้าเว็บไซต์
        response = self.client.get("/")

        # ตรวจสอบว่ามีข้อความ Version 2.1
        self.assertIn(b"Version 2.1", response.data)

    # ทดสอบ API Health Check
    def test_health_status(self):

        # เรียกใช้งาน API /health
        response = self.client.get("/health")

        # ตรวจสอบว่า API ตอบกลับ HTTP 200
        self.assertEqual(response.status_code, 200)

        # แปลงข้อมูล JSON เป็น Python Dictionary
        data = response.get_json()

        # ตรวจสอบสถานะของแอปพลิเคชัน
        self.assertEqual(data["status"], "healthy")

        # ตรวจสอบชื่อแอปพลิเคชัน
        self.assertEqual(data["application"], "flask-cicd-demo")

    # ทดสอบเวอร์ชันของ API
    def test_health_version(self):

        # เรียกใช้งาน API /health
        response = self.client.get("/health")

        # รับข้อมูล JSON
        data = response.get_json()

        # ตรวจสอบว่าเป็น Version 2.1
        self.assertEqual(data["version"], "2.1")


# เริ่มทำงานระบบทดสอบเมื่อเรียกไฟล์นี้โดยตรง
if __name__ == "__main__":

    # เรียกใช้งานชุดทดสอบทั้งหมด
    unittest.main()
