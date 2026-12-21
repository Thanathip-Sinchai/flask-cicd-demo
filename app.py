
from flask import Flask, jsonify  # นำเข้า Flask สำหรับสร้างเว็บไซต์ และ jsonify สำหรับส่งข้อมูล JSON

app = Flask(__name__)  # สร้างแอปพลิเคชัน Flask โดยใช้ไฟล์นี้เป็นจุดเริ่มต้น

@app.route("/")  # กำหนด URL หน้าแรกของเว็บไซต์
def home():  # สร้างฟังก์ชันสำหรับแสดงหน้าแรก
    return """
    <!DOCTYPE html> <!-- ประกาศว่าเอกสารนี้ใช้ HTML5 -->
    <html>
    <head>
        <title>Flask CI/CD Demo</title> <!-- ชื่อเว็บไซต์ที่แสดงบนแท็บเบราว์เซอร์ -->
        <style>
            body {
                font-family: Arial, sans-serif; /* กำหนดรูปแบบตัวอักษร */
                text-align: center; /* จัดข้อความให้อยู่ตรงกลาง */
                margin-top: 100px; /* เพิ่มระยะห่างจากด้านบน */
                background: #f0f4f8; /* กำหนดสีพื้นหลัง */
            }
            .card {
                background: white; /* กำหนดสีพื้นหลังของกล่อง */
                padding: 40px; /* เพิ่มพื้นที่ว่างภายในกล่อง */
                margin: auto; /* จัดกล่องให้อยู่ตรงกลาง */
                width: 350px; /* กำหนดความกว้างของกล่อง */
                border-radius: 15px; /* ทำให้มุมกล่องโค้งมน */
                box-shadow: 0 4px 12px #0002; /* เพิ่มเงาให้กล่อง */
            }
            h1 { color: #2563eb; } /* กำหนดสีหัวข้อ */
            p { color: #475569; } /* กำหนดสีข้อความทั่วไป */
        </style>
    </head>
    <body>
        <div class="card"> <!-- สร้างกล่องสำหรับแสดงเนื้อหา -->
            <h1>Hello DevOps!</h1> <!-- แสดงหัวข้อหลัก -->
            <p>My First Flask CI/CD Project</p> <!-- แสดงรายละเอียดโปรเจกต์ -->
            <p>Status: Running Successfully</p> <!-- แสดงสถานะเว็บไซต์ -->
        </div>
    </body>
    </html>
    """  # ส่ง HTML กลับไปแสดงบนหน้าเว็บไซต์

@app.route("/health")  # กำหนด URL สำหรับตรวจสอบสถานะเว็บไซต์
def health():  # สร้างฟังก์ชันตรวจสอบสถานะ
    return jsonify({  # แปลงข้อมูล Python Dictionary ให้เป็น JSON
        "status": "healthy",  # แสดงว่าเว็บไซต์ทำงานปกติ
        "application": "flask-cicd-demo"  # ระบุชื่อแอปพลิเคชัน
    })

if __name__ == "__main__":  # ตรวจสอบว่าไฟล์นี้ถูกรันโดยตรงหรือไม่
    app.run(host="0.0.0.0", port=5000)  # เปิดเว็บไซต์ให้รับการเชื่อมต่อทุก Network Interface ผ่าน Port 5000
