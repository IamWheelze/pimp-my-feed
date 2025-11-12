"""
Background scheduler for automatic posting
Uses APScheduler to run posts at random intervals
"""
import random
import logging
from datetime import datetime
from typing import Optional, List

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger

from app.config import Config
from app.content_generator import ContentGenerator
from app.social_media import MultiPlatformPoster

# Set up logging
logging.basicConfig(
    level=logging.INFO if Config.DEBUG else logging.WARNING,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class PimpMyFeedScheduler:
    """
    Main scheduler that generates and posts content automatically
    """

    def __init__(self, platforms: Optional[List[str]] = None):
        """
        Initialize the scheduler

        Args:
            platforms: List of platforms to post to (default: ['mock'])
        """
        self.generator = ContentGenerator()
        self.poster = MultiPlatformPoster(platforms or ['mock'])
        self.scheduler = BackgroundScheduler(timezone=Config.TIMEZONE)
        self.is_running = False

        logger.info("PimpMyFeedScheduler initialized")

    def _generate_and_post(self):
        """
        Generate content and post to all configured platforms
        This is the main job that runs on schedule
        """
        try:
            # Generate fake content
            content = self.generator.generate_post()

            logger.info(f"Generated post: {content['content'][:50]}...")

            # Post to platforms
            results = self.poster.post(content)

            # Log results
            for result in results:
                if result['status'] == 'success':
                    logger.info(
                        f"✓ Posted to {result['platform']}: "
                        f"{content['content'][:50]}..."
                    )
                else:
                    logger.error(
                        f"✗ Failed to post to {result['platform']}: "
                        f"{result.get('message', 'Unknown error')}"
                    )

            # Schedule next post at random interval
            self._schedule_next_post()

        except Exception as e:
            logger.error(f"Error in _generate_and_post: {str(e)}")

    def _schedule_next_post(self):
        """Schedule the next post at a random interval"""
        # Random interval between min and max (in minutes)
        interval_minutes = random.randint(
            Config.POST_INTERVAL_MIN,
            Config.POST_INTERVAL_MAX
        )

        logger.info(f"Next post scheduled in {interval_minutes} minutes")

        # Schedule the next job
        self.scheduler.add_job(
            self._generate_and_post,
            'interval',
            minutes=interval_minutes,
            id='next_post',
            replace_existing=True
        )

    def start(self):
        """Start the scheduler"""
        if self.is_running:
            logger.warning("Scheduler is already running")
            return

        logger.info("Starting Pimp My Feed scheduler...")
        logger.info(f"Post interval: {Config.POST_INTERVAL_MIN}-{Config.POST_INTERVAL_MAX} minutes")

        # Start the scheduler
        self.scheduler.start()
        self.is_running = True

        # Schedule first post immediately
        self.scheduler.add_job(
            self._generate_and_post,
            'date',
            run_date=datetime.now(),
            id='first_post'
        )

        logger.info("Scheduler started! Posts will be generated automatically.")

    def stop(self):
        """Stop the scheduler"""
        if not self.is_running:
            logger.warning("Scheduler is not running")
            return

        logger.info("Stopping scheduler...")
        self.scheduler.shutdown()
        self.is_running = False
        logger.info("Scheduler stopped")

    def post_now(self) -> List[dict]:
        """
        Manually trigger a post immediately

        Returns:
            List of posting results
        """
        logger.info("Manual post triggered")
        content = self.generator.generate_post()
        results = self.poster.post(content)
        return results

    def get_status(self) -> dict:
        """
        Get scheduler status information

        Returns:
            Dict with status information
        """
        return {
            "is_running": self.is_running,
            "next_run_time": self.scheduler.get_jobs()[0].next_run_time if self.scheduler.get_jobs() else None,
            "platforms": self.poster.platforms,
            "post_interval": f"{Config.POST_INTERVAL_MIN}-{Config.POST_INTERVAL_MAX} minutes",
            "total_posts": self.poster.posters.get('mock').db.get_post_count() if 'mock' in self.poster.posters else 0
        }
