#!/usr/bin/env python3
"""
Spicenet Daily Check-in Automation Bot
Automates daily tasks and check-ins for Spicenet portal
"""

import requests
import json
import time
import logging
from datetime import datetime
from typing import Dict, List, Optional
import os
from dataclasses import dataclass

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('spicenet_bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

@dataclass
class TaskStatus:
    """Data class for task status"""
    task_id: str
    name: str
    completed: bool
    points: int
    description: str

class SpicenetBot:
    """Spicenet automation bot for daily tasks"""
    
    def __init__(self, wallet_address: str, auth_token: str):
        self.wallet_address = wallet_address
        self.auth_token = auth_token
        self.base_url = "https://portal-api.spicenet.io/api/v1"
        self.challenge_id = "1"  # Based on the HAR file
        
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'en-US,en;q=0.9,id;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br, zstd',
            'Origin': 'https://portal.spicenet.io',
            'Referer': 'https://portal.spicenet.io/',
            'Content-Type': 'application/json'
        })
        
    def authenticate(self) -> bool:
        """Authenticate with Spicenet using wallet and token"""
        try:
            # Prepare authentication data
            auth_data = {
                "address": self.wallet_address,
                "token": self.auth_token
            }
            
            # You may need to adjust this endpoint based on actual authentication flow
            auth_url = f"{self.base_url}/auth/wallet"
            
            response = self.session.post(auth_url, json=auth_data)
            
            if response.status_code == 200:
                logger.info("Authentication successful!")
                auth_result = response.json()
                
                # Update session with any auth tokens
                if 'access_token' in auth_result:
                    self.session.headers.update({
                        'Authorization': f"Bearer {auth_result['access_token']}"
                    })
                
                return True
            else:
                logger.error(f"Authentication failed: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"Authentication error: {str(e)}")
            return False
    
    def get_challenge_info(self) -> Optional[Dict]:
        """Get challenge information"""
        try:
            url = f"{self.base_url}/challenges/spicenet/{self.challenge_id}"
            response = self.session.get(url)
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Failed to get challenge info: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error getting challenge info: {str(e)}")
            return None
    
    def get_tasks_status(self) -> List[TaskStatus]:
        """Get current tasks status"""
        try:
            url = f"{self.base_url}/challenges/spicenet/tasks-status/{self.challenge_id}"
            response = self.session.get(url)
            
            if response.status_code == 200:
                data = response.json()
                tasks = []
                
                # Parse tasks from response
                if 'tasks' in data:
                    for task_data in data['tasks']:
                        task = TaskStatus(
                            task_id=task_data.get('id', ''),
                            name=task_data.get('name', ''),
                            completed=task_data.get('completed', False),
                            points=task_data.get('points', 0),
                            description=task_data.get('description', '')
                        )
                        tasks.append(task)
                
                return tasks
            else:
                logger.error(f"Failed to get tasks status: {response.status_code}")
                return []
                
        except Exception as e:
            logger.error(f"Error getting tasks status: {str(e)}")
            return []
    
    def complete_task(self, task_id: str) -> bool:
        """Complete a specific task"""
        try:
            url = f"{self.base_url}/challenges/spicenet/tasks/{task_id}/complete"
            
            # Prepare completion data
            completion_data = {
                "address": self.wallet_address,
                "task_id": task_id,
                "challenge_id": self.challenge_id
            }
            
            response = self.session.post(url, json=completion_data)
            
            if response.status_code == 200:
                logger.info(f"Task {task_id} completed successfully!")
                return True
            else:
                logger.error(f"Failed to complete task {task_id}: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"Error completing task {task_id}: {str(e)}")
            return False
    
    def daily_checkin(self) -> bool:
        """Perform daily check-in"""
        try:
            url = f"{self.base_url}/challenges/spicenet/checkin"
            
            checkin_data = {
                "address": self.wallet_address,
                "challenge_id": self.challenge_id,
                "timestamp": int(time.time())
            }
            
            response = self.session.post(url, json=checkin_data)
            
            if response.status_code == 200:
                logger.info("Daily check-in completed!")
                return True
            else:
                logger.error(f"Daily check-in failed: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"Error during daily check-in: {str(e)}")
            return False
    
    def claim_rewards(self) -> bool:
        """Claim available rewards"""
        try:
            url = f"{self.base_url}/challenges/spicenet/claim"
            
            claim_data = {
                "address": self.wallet_address,
                "challenge_id": self.challenge_id
            }
            
            response = self.session.post(url, json=claim_data)
            
            if response.status_code == 200:
                logger.info("Rewards claimed successfully!")
                return True
            else:
                logger.error(f"Failed to claim rewards: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"Error claiming rewards: {str(e)}")
            return False
    
    def get_leaderboard(self, page: int = 0, limit: int = 10) -> Optional[Dict]:
        """Get leaderboard information"""
        try:
            url = f"{self.base_url}/challenges/spicenet/leaderboard/{self.challenge_id}"
            params = {"page": page, "limit": limit}
            
            response = self.session.get(url, params=params)
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Failed to get leaderboard: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error getting leaderboard: {str(e)}")
            return None
    
    def run_daily_automation(self) -> bool:
        """Run complete daily automation sequence"""
        logger.info("Starting Spicenet daily automation...")
        
        # Step 1: Authenticate
        if not self.authenticate():
            logger.error("Authentication failed. Stopping automation.")
            return False
        
        # Step 2: Get challenge info
        challenge_info = self.get_challenge_info()
        if challenge_info:
            logger.info(f"Challenge info: {challenge_info.get('name', 'Unknown')}")
        
        # Step 3: Perform daily check-in
        self.daily_checkin()
        
        # Step 4: Get tasks and complete them
        tasks = self.get_tasks_status()
        logger.info(f"Found {len(tasks)} tasks")
        
        completed_tasks = 0
        for task in tasks:
            if not task.completed:
                logger.info(f"Attempting to complete task: {task.name}")
                if self.complete_task(task.task_id):
                    completed_tasks += 1
                    time.sleep(2)  # Wait between tasks
            else:
                logger.info(f"Task already completed: {task.name}")
        
        logger.info(f"Completed {completed_tasks} new tasks")
        
        # Step 5: Claim rewards
        self.claim_rewards()
        
        # Step 6: Check leaderboard position
        leaderboard = self.get_leaderboard(limit=100)
        if leaderboard and 'data' in leaderboard:
            for i, entry in enumerate(leaderboard['data']):
                if entry.get('address', '').lower() == self.wallet_address.lower():
                    logger.info(f"Current leaderboard position: #{i+1}")
                    break
        
        logger.info("Daily automation completed!")
        return True

def load_config(config_file: str = "config.json") -> Dict:
    """Load configuration from file"""
    try:
        with open(config_file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        logger.error(f"Config file {config_file} not found")
        return {}
    except json.JSONDecodeError:
        logger.error(f"Invalid JSON in {config_file}")
        return {}

def main():
    """Main function"""
    # Load configuration
    config = load_config()
    
    if not config:
        logger.error("No configuration found. Please create config.json")
        return
    
    wallet_address = config.get('wallet_address')
    auth_token = config.get('auth_token')
    
    if not wallet_address or not auth_token:
        logger.error("Missing wallet_address or auth_token in configuration")
        return
    
    # Initialize bot
    bot = SpicenetBot(wallet_address, auth_token)
    
    # Run automation
    success = bot.run_daily_automation()
    
    if success:
        logger.info("Automation completed successfully!")
    else:
        logger.error("Automation failed!")

if __name__ == "__main__":
    main()