#!/usr/bin/env python3
"""
Quick start script for Ticket System
Быстрый запуск тикетной системы
"""

import subprocess
import sys
import os

def main():
    print("🎫 TICKET SYSTEM - QUICK START")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not os.path.exists("main.py"):
        print("❌ Error: main.py not found!")
        print("Make sure you're in the project directory.")
        input("Press Enter to exit...")
        return
    
    # Install dependencies
    print("📦 Installing dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True)
        print("✅ Dependencies installed!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        input("Press Enter to exit...")
        return
    
    # Create static directory
    os.makedirs("static", exist_ok=True)
    
    print("\n🚀 Starting server...")
    print("📱 Open browser: http://localhost:8001")
    print("📝 Press Ctrl+C to stop")
    print()
    
    # Start server
    try:
        subprocess.run([sys.executable, "main.py"])
    except KeyboardInterrupt:
        print("\n👋 Server stopped")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
