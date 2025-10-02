#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ВРЕМЕННОЕ ИСПРАВЛЕНИЕ ПРОБЛЕМЫ С ПАРОЛЕМ
Этот скрипт создает пользователя напрямую в базе данных
"""

import sqlite3
import os
import sys
from passlib.context import CryptContext

print("🔧 ВРЕМЕННОЕ ИСПРАВЛЕНИЕ ПРОБЛЕМЫ С ПАРОЛЕМ")
print("=" * 50)

# Настройка bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def safe_password_hash(password):
    """Безопасное хеширование с ограничением длины"""
    # Обрезаем до 20 символов для гарантии
    if len(password) > 20:
        password = password[:20]
        print(f"⚠️ Пароль обрезан до: {password}")
    
    # Дополнительная проверка для bcrypt (72 байта)
    password_bytes = password.encode('utf-8')
    if len(password_bytes) > 72:
        # Обрезаем по байтам, не по символам
        password = password_bytes[:72].decode('utf-8', errors='ignore')
        print(f"⚠️ Пароль обрезан по байтам до: {password}")
    
    return pwd_context.hash(password)

try:
    # Подключаемся к базе данных
    db_path = 'tickets.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print(f"📁 База данных: {os.path.abspath(db_path)}")
    
    # Создаем таблицу пользователей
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
    
    # Данные для тестового пользователя
    username = "admin"
    email = "admin@test.com"
    password = "123456"  # Очень короткий пароль - 6 символов
    
    print(f"👤 Создание пользователя: {username}")
    print(f"📧 Email: {email}")
    print(f"🔑 Пароль: {password} (длина: {len(password)} символов)")
    
    # Проверяем существование
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    existing = cursor.fetchone()
    
    if existing:
        print(f"✅ Пользователь '{username}' уже существует (ID: {existing[0]})")
    else:
        # Хешируем пароль безопасно
        hashed_password = safe_password_hash(password)
        print(f"🔐 Пароль захеширован успешно")
        
        # Вставляем пользователя
        cursor.execute('''
        INSERT INTO users (username, email, hashed_password, is_agent)
        VALUES (?, ?, ?, ?)
        ''', (username, email, hashed_password, True))
        
        conn.commit()
        print(f"✅ Пользователь создан успешно!")
    
    # Проверяем общее количество пользователей
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    print(f"📊 Всего пользователей в базе: {count}")
    
    print()
    print("🎯 ДАННЫЕ ДЛЯ ВХОДА:")
    print(f"   Логин: {username}")
    print(f"   Пароль: {password}")
    print("   Роль: Агент поддержки")
    print()
    print("🌐 Откройте браузер: http://localhost:8001/login")
    print()
    
except Exception as e:
    print(f"❌ Ошибка: {e}")
    import traceback
    traceback.print_exc()
    
finally:
    if 'conn' in locals():
        conn.close()
        print("📁 Соединение с базой данных закрыто")

print("=" * 50)
input("Нажмите Enter для выхода...")
