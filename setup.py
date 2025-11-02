#!/usr/bin/env python3
"""
Spicenet Bot Setup Script
Helps users configure and set up the bot
"""

import json
import os
import sys
import requests
from typing import Dict

def create_config():
    """Interactive configuration setup"""
    print("=" * 50)
    print("Spicenet Bot Configuration Setup")
    print("=" * 50)
    
    config = {}
    
    # Get wallet address
    wallet_address = input("Enter your wallet address: ").strip()
    if not wallet_address:
        print("Error: Wallet address is required!")
        return False
    
    config['wallet_address'] = wallet_address
    
    # Get auth token
    print("\nTo get your auth token:")
    print("1. Open browser and go to https://portal.spicenet.io")
    print("2. Open Developer Tools (F12)")
    print("3. Go to Network tab")
    print("4. Connect your wallet and perform any action")
    print("5. Look for API requests and find the authorization token")
    
    auth_token = input("\nEnter your auth token: ").strip()
    if not auth_token:
        print("Error: Auth token is required!")
        return False
    
    config['auth_token'] = auth_token
    
    # Settings
    print("\n--- Bot Settings ---")
    
    config['settings'] = {
        'auto_complete_tasks': True,
        'auto_claim_rewards': True,
        'daily_checkin': True,
        'delay_between_tasks': 2,
        'max_retries': 3
    }
    
    # Schedule settings
    print("\n--- Schedule Settings ---")
    enable_schedule = input("Enable automatic scheduling? (y/n): ").lower().startswith('y')
    
    if enable_schedule:
        schedule_time = input("Enter time for daily run (HH:MM format, e.g., 08:00): ").strip()
        if not schedule_time:
            schedule_time = "08:00"
        
        config['schedule'] = {
            'enabled': True,
            'time': schedule_time,
            'timezone': 'Asia/Jakarta'
        }
    else:
        config['schedule'] = {
            'enabled': False,
            'time': '08:00',
            'timezone': 'Asia/Jakarta'
        }
    
    # Notifications (optional)
    config['notifications'] = {
        'telegram': {
            'enabled': False,
            'bot_token': '',
            'chat_id': ''
        },
        'discord': {
            'enabled': False,
            'webhook_url': ''
        }
    }
    
    # Save configuration
    try:
        with open('config.json', 'w') as f:
            json.dump(config, f, indent=2)
        
        print("\n✅ Configuration saved to config.json")
        return True
        
    except Exception as e:
        print(f"\n❌ Error saving configuration: {str(e)}")
        return False

def test_configuration():
    """Test the configuration"""
    print("\n" + "=" * 50)
    print("Testing Configuration")
    print("=" * 50)
    
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
        
        wallet_address = config.get('wallet_address')
        auth_token = config.get('auth_token')
        
        if not wallet_address or not auth_token:
            print("❌ Missing wallet address or auth token in config")
            return False
        
        print(f"✅ Wallet Address: {wallet_address}")
        print(f"✅ Auth Token: {auth_token[:10]}...")
        
        # Test basic connectivity
        try:
            response = requests.get("https://portal-api.spicenet.io/api/v1/challenges/spicenet/1", timeout=10)
            if response.status_code == 200:
                print("✅ Spicenet API is accessible")
            else:
                print(f"⚠️  Spicenet API returned status: {response.status_code}")
        except requests.RequestException as e:
            print(f"❌ Error connecting to Spicenet API: {str(e)}")
        
        return True
        
    except FileNotFoundError:
        print("❌ config.json not found. Please run setup first.")
        return False
    except json.JSONDecodeError:
        print("❌ Invalid JSON in config.json")
        return False

def install_requirements():
    """Install required packages"""
    print("\n" + "=" * 50)
    print("Installing Requirements")
    print("=" * 50)
    
    try:
        import subprocess
        
        print("Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {str(e)}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")
        return False

def main():
    """Main setup function"""
    print("🤖 Spicenet Bot Setup")
    print("Choose an option:")
    print("1. Setup configuration")
    print("2. Test configuration")
    print("3. Install requirements")
    print("4. Complete setup (all steps)")
    print("5. Exit")
    
    choice = input("\nEnter your choice (1-5): ").strip()
    
    if choice == "1":
        create_config()
    elif choice == "2":
        test_configuration()
    elif choice == "3":
        install_requirements()
    elif choice == "4":
        print("Running complete setup...")
        if install_requirements():
            if create_config():
                test_configuration()
                print("\n🎉 Setup completed! You can now run the bot with:")
                print("python spicenet_bot.py")
                print("or use the scheduler:")
                print("python scheduler.py")
    elif choice == "5":
        print("Goodbye!")
        sys.exit(0)
    else:
        print("Invalid choice. Please try again.")
        main()

if __name__ == "__main__":
    main()