# Flask CI/CD Demo

โปรเจกต์ตัวอย่างการพัฒนา Web Application ด้วย Flask
และนำระบบ CI/CD มาใช้ร่วมกับ Docker, GitHub Actions
และ Docker Hub เพื่อทดสอบ สร้าง และเผยแพร่ Docker Image โดยอัตโนมัติ

## 1. Project Overview

โปรเจกต์นี้มีวัตถุประสงค์เพื่อศึกษาและทดลองกระบวนการ DevOps
ตั้งแต่การพัฒนาแอปพลิเคชัน การทดสอบอัตโนมัติ
การสร้าง Docker Image และการเผยแพร่ Image ไปยัง Docker Hub

## 2. Technologies Used

- Python 3.14
- Flask 3.1.3
- Docker
- Docker Hub
- Git
- GitHub
- GitHub Actions
- Ubuntu / WSL

## 3. Project Structure

```text
flask-cicd-demo/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── app.py
├── test_app.py
├── Dockerfile
├── requirements.txt
├── .dockerignore
├── .gitignore
└── README.md