import os
from dotenv import load_dotenv

#To load variables from .env file
load_dotenv()

# Database configuration

DB_CONFIG = {
    'host' : os.getenv('DB_HOST', 'localhost'),
    'port' : os.getenv('DB_PORT','5432'),
    'database' : os.getenv('DB_NAME','vizag_realestate'),
    'user' : os.getenv('DB_USER','posgtgres'),
    'password':os.getenv('DB_PASSWORD','postgres')
}

# SQLAlchemy connection string
DATABASE_URL = {
    f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}"
    f"@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
}

#File paths

RAW_DATA_PATH = 'data/raw/'
PROCESSED_DATA_PATH = 'data/processes/'

#Project settings

PROJECT_NAME = 'Vizag Real Estate Analytics'
VERSION = '1.0.0'

if __name__ == "__main__":
    print(f"Project: {PROJECT_NAME}")
    print(f"Database: {DB_CONFIG['database']} on {DB_CONFIG['host']}")
    print("Config loaded successfully")