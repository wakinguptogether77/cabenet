#!/usr/bin/env python3
"""
Spicenet Bot Scheduler
Runs the bot automatically at scheduled times
"""

import schedule
import time
import logging
import json
from datetime import datetime
from spicenet_bot import SpicenetBot, load_config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scheduler.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def run_scheduled_bot():
    """Run the bot on schedule"""
    logger.info("=" * 50)
    logger.info(f"Running scheduled Spicenet bot at {datetime.now()}")
    logger.info("=" * 50)
    
    try:
        # Load configuration
        config = load_config()
        
        if not config:
            logger.error("No configuration found")
            return
        
        wallet_address = config.get('wallet_address')
        auth_token = config.get('auth_token')
        
        if not wallet_address or not auth_token:
            logger.error("Missing wallet_address or auth_token in configuration")
            return
        
        # Initialize and run bot
        bot = SpicenetBot(wallet_address, auth_token)
        success = bot.run_daily_automation()
        
        if success:
            logger.info("Scheduled bot run completed successfully!")
        else:
            logger.error("Scheduled bot run failed!")
            
    except Exception as e:
        logger.error(f"Error in scheduled bot run: {str(e)}")

def main():
    """Main scheduler function"""
    # Load configuration
    config = load_config()
    
    if not config:
        logger.error("No configuration found. Please create config.json")
        return
    
    # Get schedule settings
    schedule_config = config.get('schedule', {})
    
    if not schedule_config.get('enabled', False):
        logger.info("Scheduler is disabled in configuration")
        return
    
    # Default to 8 AM if no time specified
    schedule_time = schedule_config.get('time', '08:00')
    
    # Schedule the bot
    schedule.every().day.at(schedule_time).do(run_scheduled_bot)
    
    logger.info(f"Spicenet bot scheduled to run daily at {schedule_time}")
    logger.info("Press Ctrl+C to stop the scheduler")
    
    # Keep the scheduler running
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
    except KeyboardInterrupt:
        logger.info("Scheduler stopped by user")

if __name__ == "__main__":
    main()