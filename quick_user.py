# -*- coding: utf-8 -*-
import sqlite3
import sys
import os
from passlib.context import CryptContext

# Настройка кодировки
if sys.platform == "win32":
    os.system("chcp 65001 >nul")

print("БЫСТРОЕ СОЗДАНИЕ ПОЛЬЗОВАТЕЛЯ")
print("=" * 30)

# Настройка bcrypt с исправлением
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def safe_hash_password(password):
    """Безопасное хеширование пароля с ограничением длины"""
    # Ограничиваем до 20 символов для безопасности
    if len(password) > 20:
        password = password[:20]
        print(f"⚠️ Пароль обрезан до 20 символов")
    
    # Дополнительная проверка для bcrypt
    if len(password.encode('utf-8')) > 72:
        password = password[:72]
    
    return pwd_context.hash(password)

# Подключаемся к базе данных
try:
    conn = sqlite3.connect('tickets.db')
    cursor = conn.cursor()
    
    # Создаем таблицу если не существует
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username VARCHAR UNIQUE NOT NULL,
        email VARCHAR UNIQUE NOT NULL,
        hashed_password VARCHAR NOT NULL,
        is_agent BOOLEAN DEFAULT 0,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Создаем тестового пользователя с коротким паролем
    username = "admin"
    email = "admin@test.com"
    password = "admin123"  # Короткий пароль - 8 символов
    
    # Проверяем, существует ли пользователь
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    if cursor.fetchone():
        print(f"✅ Пользователь '{username}' уже существует")
    else:
        # Создаем пользователя
        hashed_password = safe_hash_password(password)
        cursor.execute('''
        INSERT INTO users (username, email, hashed_password, is_agent)
        VALUES (?, ?, ?, ?)
        ''', (username, email, hashed_password, True))
        
        conn.commit()
        print(f"✅ Пользователь создан успешно!")
    
    print()
    print("ДАННЫЕ ДЛЯ ВХОДА:")
    print(f"Логин: {username}")
    print(f"Пароль: {password}")
    print("Роль: Агент поддержки")
    print()
    print("Откройте браузер: http://localhost:8001/login")
    
except Exception as e:
    print(f"❌ Ошибка: {e}")
finally:
    if 'conn' in locals():
        conn.close()

input("Нажмите Enter для выхода...")
