"""
Social media integration framework
Supports mock posting (for testing) and real API integrations
"""
import sqlite3
from datetime import datetime
from typing import Dict, List, Optional
from pathlib import Path

from app.config import Config


class PostDatabase:
    """SQLite database for tracking posted content"""

    def __init__(self, db_path: Optional[Path] = None):
        self.db_path = db_path or Config.DATABASE_PATH
        self._init_database()

    def _init_database(self):
        """Initialize database schema"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS posts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    content TEXT NOT NULL,
                    category TEXT,
                    platform TEXT NOT NULL,
                    status TEXT DEFAULT 'posted',
                    posted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    metadata TEXT
                )
            """)
            conn.commit()

    def add_post(self, content: str, category: str, platform: str,
                 metadata: Optional[str] = None) -> int:
        """Add a new post to the database"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("""
                INSERT INTO posts (content, category, platform, metadata)
                VALUES (?, ?, ?, ?)
            """, (content, category, platform, metadata))
            conn.commit()
            return cursor.lastrowid

    def get_recent_posts(self, limit: int = 10) -> List[Dict]:
        """Get recent posts"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute("""
                SELECT * FROM posts
                ORDER BY posted_at DESC
                LIMIT ?
            """, (limit,))
            return [dict(row) for row in cursor.fetchall()]

    def get_post_count(self) -> int:
        """Get total number of posts"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT COUNT(*) FROM posts")
            return cursor.fetchone()[0]


class SocialMediaPoster:
    """
    Base class for social media posting
    Can be extended for real API integrations
    """

    def __init__(self):
        self.db = PostDatabase()

    def post(self, content: Dict[str, str]) -> Dict[str, str]:
        """
        Post content to social media (mock implementation)

        Args:
            content: Dict with 'content', 'category', 'timestamp'

        Returns:
            Result dict with status and details
        """
        raise NotImplementedError("Subclasses must implement post()")


class MockPoster(SocialMediaPoster):
    """
    Mock poster for testing - doesn't actually post to social media
    Just logs to database and console
    """

    def post(self, content: Dict[str, str]) -> Dict[str, str]:
        """
        'Post' content by logging it (mock)

        Args:
            content: Dict with 'content', 'category', 'timestamp'

        Returns:
            Result dict with status
        """
        post_id = self.db.add_post(
            content=content['content'],
            category=content['category'],
            platform='mock'
        )

        result = {
            "status": "success",
            "platform": "mock",
            "post_id": post_id,
            "message": "Post logged successfully (mock mode)",
            "content": content['content']
        }

        return result


class TwitterPoster(SocialMediaPoster):
    """
    Twitter/X integration (placeholder for real implementation)
    """

    def __init__(self):
        super().__init__()
        # Initialize Twitter API client here
        # import tweepy
        # self.api = tweepy.Client(...)

    def post(self, content: Dict[str, str]) -> Dict[str, str]:
        """Post to Twitter"""
        # TODO: Implement real Twitter posting
        # response = self.api.create_tweet(text=content['content'])

        # For now, fall back to mock
        post_id = self.db.add_post(
            content=content['content'],
            category=content['category'],
            platform='twitter'
        )

        return {
            "status": "success",
            "platform": "twitter",
            "post_id": post_id,
            "message": "Twitter integration not yet implemented (mock mode)"
        }


class InstagramPoster(SocialMediaPoster):
    """
    Instagram integration (placeholder for real implementation)
    """

    def __init__(self):
        super().__init__()
        # Initialize Instagram API client here

    def post(self, content: Dict[str, str]) -> Dict[str, str]:
        """Post to Instagram"""
        # TODO: Implement real Instagram posting
        # Note: Instagram requires images, so content generation would need to include that

        post_id = self.db.add_post(
            content=content['content'],
            category=content['category'],
            platform='instagram'
        )

        return {
            "status": "success",
            "platform": "instagram",
            "post_id": post_id,
            "message": "Instagram integration not yet implemented (mock mode)"
        }


class FacebookPoster(SocialMediaPoster):
    """
    Facebook integration (placeholder for real implementation)
    """

    def __init__(self):
        super().__init__()
        # Initialize Facebook API client here

    def post(self, content: Dict[str, str]) -> Dict[str, str]:
        """Post to Facebook"""
        # TODO: Implement real Facebook posting

        post_id = self.db.add_post(
            content=content['content'],
            category=content['category'],
            platform='facebook'
        )

        return {
            "status": "success",
            "platform": "facebook",
            "post_id": post_id,
            "message": "Facebook integration not yet implemented (mock mode)"
        }


class MultiPlatformPoster:
    """
    Post to multiple platforms at once
    """

    def __init__(self, platforms: Optional[List[str]] = None):
        """
        Initialize posters for specified platforms

        Args:
            platforms: List of platform names (default: ['mock'])
        """
        self.platforms = platforms or ['mock']
        self.posters = self._init_posters()

    def _init_posters(self) -> Dict[str, SocialMediaPoster]:
        """Initialize poster instances"""
        posters = {}

        platform_classes = {
            'mock': MockPoster,
            'twitter': TwitterPoster,
            'instagram': InstagramPoster,
            'facebook': FacebookPoster,
        }

        for platform in self.platforms:
            if platform in platform_classes:
                posters[platform] = platform_classes[platform]()

        return posters

    def post(self, content: Dict[str, str]) -> List[Dict[str, str]]:
        """
        Post content to all configured platforms

        Args:
            content: Content dict to post

        Returns:
            List of result dicts from each platform
        """
        results = []

        for platform_name, poster in self.posters.items():
            try:
                result = poster.post(content)
                results.append(result)
            except Exception as e:
                results.append({
                    "status": "error",
                    "platform": platform_name,
                    "message": f"Failed to post: {str(e)}"
                })

        return results
