"""
Configuration management for Pimp My Feed
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration"""

    # Base paths
    BASE_DIR = Path(__file__).parent.parent
    TEMPLATES_DIR = BASE_DIR / "templates"
    DATABASE_DIR = BASE_DIR / "database"

    # Posting schedule (in minutes)
    POST_INTERVAL_MIN = int(os.getenv("POST_INTERVAL_MIN", "60"))
    POST_INTERVAL_MAX = int(os.getenv("POST_INTERVAL_MAX", "240"))

    # Content generation
    USE_AI = os.getenv("USE_AI", "false").lower() == "true"
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

    # Social media (for future real integrations)
    TWITTER_API_KEY = os.getenv("TWITTER_API_KEY")
    TWITTER_API_SECRET = os.getenv("TWITTER_API_SECRET")
    TWITTER_ACCESS_TOKEN = os.getenv("TWITTER_ACCESS_TOKEN")
    TWITTER_ACCESS_SECRET = os.getenv("TWITTER_ACCESS_SECRET")

    INSTAGRAM_USERNAME = os.getenv("INSTAGRAM_USERNAME")
    INSTAGRAM_PASSWORD = os.getenv("INSTAGRAM_PASSWORD")

    FACEBOOK_ACCESS_TOKEN = os.getenv("FACEBOOK_ACCESS_TOKEN")

    # App settings
    DEBUG = os.getenv("DEBUG", "true").lower() == "true"
    TIMEZONE = os.getenv("TIMEZONE", "UTC")

    # Database
    DATABASE_PATH = DATABASE_DIR / "posts.db"

    @classmethod
    def ensure_directories(cls):
        """Ensure all required directories exist"""
        cls.TEMPLATES_DIR.mkdir(exist_ok=True)
        cls.DATABASE_DIR.mkdir(exist_ok=True)
