
# นำเข้า Flask สำหรับสร้างเว็บไซต์ และ jsonify สำหรับส่งข้อมูลในรูปแบบ JSON
from flask import Flask, jsonify

# สร้างแอปพลิเคชัน Flask โดยใช้ไฟล์นี้เป็นจุดเริ่มต้น
app = Flask(__name__)


# กำหนด URL หน้าแรกของเว็บไซต์ เมื่อผู้ใช้เข้ามาที่ /
@app.route("/")
def home():

    # ส่ง HTML กลับไปแสดงผลบนหน้าเว็บไซต์
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <!-- กำหนดชื่อเว็บไซต์ที่แสดงบนแท็บ Browser -->
        <title>Flask CI/CD Demo</title>

        <!-- กำหนดรูปแบบการตกแต่งเว็บไซต์ด้วย CSS -->
        <style>

            /* กำหนดรูปแบบพื้นฐานของหน้าเว็บไซต์ */
            body {
                font-family: Arial, sans-serif; /* กำหนดรูปแบบตัวอักษร */
                text-align: center; /* จัดข้อความให้อยู่ตรงกลาง */
                margin-top: 100px; /* เพิ่มระยะห่างจากด้านบน */
                background: #f0f4f8; /* กำหนดสีพื้นหลัง */
            }

            /* กำหนดรูปแบบกล่องแสดงข้อมูล */
            .card {
                background: white; /* กำหนดพื้นหลังกล่องเป็นสีขาว */
                padding: 40px; /* เพิ่มพื้นที่ว่างภายในกล่อง */
                margin: auto; /* จัดกล่องให้อยู่ตรงกลาง */
                width: 350px; /* กำหนดความกว้างของกล่อง */
                border-radius: 15px; /* ทำให้มุมกล่องโค้งมน */
                box-shadow: 0 4px 12px #0002; /* เพิ่มเงาให้กล่อง */
            }

            /* กำหนดสีข้อความหัวข้อหลัก */
            h1 {
                color: #2563eb;
            }

            /* กำหนดสีข้อความทั่วไป */
            p {
                color: #475569;
            }

            /* กำหนดรูปแบบข้อความแสดงเวอร์ชัน */
            .version {
                color: #16a34a; /* กำหนดสีเขียว */
                font-weight: bold; /* ทำให้ข้อความเป็นตัวหนา */
            }

        </style>
    </head>

    <body>

        <!-- สร้างกล่องสำหรับแสดงข้อมูลของโปรเจกต์ -->
        <div class="card">

            <!-- แสดงหัวข้อหลักของเว็บไซต์ -->
            <h1>Hello Gus CI/CD Deployment!</h1>

            <!-- แสดงรายละเอียดโปรเจกต์ -->
            <p>My First Flask CI/CD Project</p>

            <!-- แสดงสถานะการทำงานของเว็บไซต์ -->
            <p>Status: Running Successfully</p>

            <!-- แสดงเวอร์ชันใหม่ เพื่อใช้ตรวจสอบการอัปเดต CI/CD -->
            <p class="version">Version 2.1 - CI/CD Updated!</p>

        </div>

    </body>
    </html>
    """


# กำหนด URL /health สำหรับตรวจสอบสถานะการทำงานของแอปพลิเคชัน
@app.route("/health")
def health():

    # ใช้ jsonify แปลงข้อมูล Python Dictionary ให้เป็น JSON
    return jsonify({

        # ระบุสถานะของแอปพลิเคชันว่าทำงานปกติ
        "status": "healthy",

        # ระบุชื่อแอปพลิเคชัน
        "application": "flask-cicd-demo",

        # ระบุเวอร์ชันปัจจุบันของแอปพลิเคชัน
        "version": "2.1"

    })


# ตรวจสอบว่าไฟล์นี้ถูกรันโดยตรงหรือไม่
if __name__ == "__main__":

    # เปิด Flask Web Server
    # host="0.0.0.0" อนุญาตให้รับการเชื่อมต่อจากทุก Network Interface
    # port=5000 กำหนดให้เว็บไซต์ทำงานผ่าน Port 5000
    app.run(host="0.0.0.0", port=5000)
