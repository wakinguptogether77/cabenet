#!/usr/bin/env python3
"""
Spicenet Bot Launcher
Simple interface to run the bot
"""

import os
import sys
import json
from datetime import datetime

def print_banner():
    """Print bot banner"""
    print("=" * 60)
    print("🤖 SPICENET AUTOMATION BOT")
    print("=" * 60)
    print(f"⏰ Current Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

def check_config():
    """Check if configuration exists"""
    if not os.path.exists('config.json'):
        print("❌ Configuration file not found!")
        print("Please run: python setup.py")
        return False
    
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
        
        if not config.get('wallet_address') or not config.get('auth_token'):
            print("❌ Incomplete configuration!")
            print("Please run: python setup.py")
            return False
        
        return True
    except:
        print("❌ Invalid configuration file!")
        return False

def main():
    """Main launcher"""
    print_banner()
    
    if not check_config():
        sys.exit(1)
    
    print("Choose an option:")
    print("1. 🚀 Run bot once")
    print("2. ⏰ Start scheduler (automatic daily runs)")
    print("3. ⚙️  Setup/Configuration")
    print("4. 📊 View logs")
    print("5. ❌ Exit")
    
    choice = input("\nEnter your choice (1-5): ").strip()
    
    if choice == "1":
        print("\n🚀 Running Spicenet bot...")
        os.system("python spicenet_bot.py")
    
    elif choice == "2":
        print("\n⏰ Starting scheduler...")
        print("Bot will run automatically according to your schedule.")
        print("Press Ctrl+C to stop.")
        os.system("python scheduler.py")
    
    elif choice == "3":
        print("\n⚙️ Opening setup...")
        os.system("python setup.py")
    
    elif choice == "4":
        print("\n📊 Recent bot logs:")
        if os.path.exists('spicenet_bot.log'):
            os.system("tail -20 spicenet_bot.log")
        else:
            print("No logs found yet.")
    
    elif choice == "5":
        print("👋 Goodbye!")
        sys.exit(0)
    
    else:
        print("❌ Invalid choice!")
        main()

if __name__ == "__main__":
    main()