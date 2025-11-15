import logging
import os

def setup_logger():
    """Setup logging configuration"""
    if not os.path.exists('logs'):
        os.makedirs('logs')
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('logs/forensic_shield.log'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)