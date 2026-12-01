import os
from pathlib import Path
from dotenv import load_dotenv

# Load env variables from .env file
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / '.env')


class Config:
    """Base application settings."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-default-key-ensure-change')
    DEBUG = False
    TESTING = False
    
    # SQLAlchemy database settings
    # Ensure database folder exists
    DB_DIR = BASE_DIR / 'database'
    DB_DIR.mkdir(exist_ok=True)
    
    # Fallback to local SQLite DB path if not set in environment
    db_path = DB_DIR / 'ironsage.db'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', f'sqlite:///{db_path.as_posix()}')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Groq API Configuration
    GROQ_API_KEY = os.environ.get('GROQ_API_KEY', '')


class DevelopmentConfig(Config):
    """Development settings."""
    DEBUG = True


class TestingConfig(Config):
    """Testing settings."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'


class ProductionConfig(Config):
    """Production settings."""
    # Ensure strict settings in production
    pass


# Map configuration keys to environment settings
config_by_name = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
