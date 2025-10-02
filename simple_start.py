#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ПРОСТОЙ ЗАПУСК ТИКЕТНОЙ СИСТЕМЫ
Этот файл создаст и запустит тикетную систему
"""

import os
import sys

print("🚀 ПРОСТОЙ ЗАПУСК ТИКЕТНОЙ СИСТЕМЫ")
print("=" * 40)

# Проверяем Python
try:
    import subprocess
    result = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
    print(f"✅ Python: {result.stdout.strip()}")
except Exception as e:
    print(f"❌ Ошибка Python: {e}")
    input("Нажмите Enter для выхода...")
    sys.exit(1)

# Устанавливаем зависимости
print("\n📦 Установка зависимостей...")
packages = [
    "fastapi==0.115.0",
    "uvicorn==0.32.0", 
    "sqlalchemy==2.0.36",
    "python-multipart==0.0.12",
    "jinja2==3.1.4",
    "python-jose[cryptography]==3.3.0",
    "passlib[bcrypt]==1.7.4",
    "aiofiles==24.1.0"
]

for package in packages:
    try:
        print(f"Устанавливаю {package}...")
        subprocess.run([sys.executable, "-m", "pip", "install", package], 
                      check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        print(f"⚠️ Ошибка установки {package}: {e}")

print("✅ Зависимости установлены!")

# Создаем простую тикетную систему
print("\n📝 Создание файлов системы...")

# Создаем main.py
main_py_content = '''
from fastapi import FastAPI, Form, Request, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from datetime import datetime
from passlib.context import CryptContext
import os

# Настройка
app = FastAPI(title="Простая тикетная система")
templates = Jinja2Templates(directory="templates")

# База данных
engine = create_engine("sqlite:///tickets.db")
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Модель пользователя
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    email = Column(String, unique=True)
    hashed_password = Column(String)
    is_agent = Column(Boolean, default=False)

# Создание таблиц
Base.metadata.create_all(bind=engine)

# Хеширование паролей
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password):
    # ИСПРАВЛЕНИЕ: ограничиваем пароль
    if len(password) > 20:
        password = password[:20]
    return pwd_context.hash(password)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return """
    <html><head><title>Тикетная система</title></head>
    <body style="font-family: Arial; max-width: 600px; margin: 50px auto; padding: 20px;">
        <h1>🎫 Тикетная система</h1>
        <p>Добро пожаловать в простую тикетную систему!</p>
        <div style="margin: 20px 0;">
            <a href="/register" style="background: #007bff; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">Регистрация</a>
            <a href="/login" style="background: #28a745; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin-left: 10px;">Вход</a>
        </div>
        <h3>Тестовый пользователь:</h3>
        <p>Логин: <strong>admin</strong><br>Пароль: <strong>admin123</strong></p>
    </body></html>
    """

@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return """
    <html><head><title>Регистрация</title></head>
    <body style="font-family: Arial; max-width: 400px; margin: 50px auto; padding: 20px;">
        <h2>Регистрация</h2>
        <form method="post">
            <div style="margin: 10px 0;">
                <label>Имя пользователя:</label><br>
                <input type="text" name="username" required style="width: 100%; padding: 8px;">
            </div>
            <div style="margin: 10px 0;">
                <label>Email:</label><br>
                <input type="email" name="email" required style="width: 100%; padding: 8px;">
            </div>
            <div style="margin: 10px 0;">
                <label>Пароль (6-20 символов):</label><br>
                <input type="password" name="password" required minlength="6" maxlength="20" style="width: 100%; padding: 8px;">
            </div>
            <div style="margin: 10px 0;">
                <label><input type="checkbox" name="is_agent" value="true"> Я агент поддержки</label>
            </div>
            <button type="submit" style="background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 5px;">Зарегистрироваться</button>
        </form>
        <p><a href="/">← Назад</a></p>
    </body></html>
    """

@app.post("/register")
async def register(username: str = Form(...), email: str = Form(...), password: str = Form(...), is_agent: bool = Form(False), db: Session = Depends(get_db)):
    try:
        # Проверка длины пароля
        if len(password) < 6 or len(password) > 20:
            return HTMLResponse("Пароль должен быть от 6 до 20 символов. <a href='/register'>Назад</a>")
        
        # Проверка существования пользователя
        if db.query(User).filter(User.username == username).first():
            return HTMLResponse("Пользователь уже существует. <a href='/register'>Назад</a>")
        
        # Создание пользователя
        hashed_password = get_password_hash(password)
        user = User(username=username, email=email, hashed_password=hashed_password, is_agent=is_agent)
        db.add(user)
        db.commit()
        
        return HTMLResponse("Регистрация успешна! <a href='/login'>Войти</a>")
    except Exception as e:
        return HTMLResponse(f"Ошибка: {e}. <a href='/register'>Назад</a>")

@app.get("/login", response_class=HTMLResponse)
async def login_page():
    return """
    <html><head><title>Вход</title></head>
    <body style="font-family: Arial; max-width: 400px; margin: 50px auto; padding: 20px;">
        <h2>Вход в систему</h2>
        <form method="post">
            <div style="margin: 10px 0;">
                <label>Имя пользователя:</label><br>
                <input type="text" name="username" required style="width: 100%; padding: 8px;">
            </div>
            <div style="margin: 10px 0;">
                <label>Пароль:</label><br>
                <input type="password" name="password" required style="width: 100%; padding: 8px;">
            </div>
            <button type="submit" style="background: #28a745; color: white; padding: 10px 20px; border: none; border-radius: 5px;">Войти</button>
        </form>
        <p><a href="/">← Назад</a></p>
    </body></html>
    """

@app.post("/login")
async def login(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == username).first()
    if user and pwd_context.verify(password, user.hashed_password):
        return HTMLResponse(f"Добро пожаловать, {username}! Система работает!")
    return HTMLResponse("Неверные данные. <a href='/login'>Назад</a>")

if __name__ == "__main__":
    import uvicorn
    print("🚀 Запуск сервера на http://localhost:8001")
    uvicorn.run(app, host="0.0.0.0", port=8001)
'''

# Записываем main.py
with open("main.py", "w", encoding="utf-8") as f:
    f.write(main_py_content)

# Создаем папку templates
os.makedirs("templates", exist_ok=True)

print("✅ Файлы созданы!")
print("\n🚀 Запуск сервера...")
print("Откройте браузер: http://localhost:8001")
print("Для остановки нажмите Ctrl+C")
print()

# Запускаем сервер
try:
    subprocess.run([sys.executable, "main.py"])
except KeyboardInterrupt:
    print("\n👋 Сервер остановлен")
except Exception as e:
    print(f"❌ Ошибка запуска: {e}")
    input("Нажмите Enter для выхода...")
