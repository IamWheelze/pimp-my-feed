#!/usr/bin/env python3
"""
Pimp My Feed - Make Your Life Look Amazing!

Main entry point for the application
"""
import sys
import time
import argparse
from pathlib import Path

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLORS_AVAILABLE = True
except ImportError:
    COLORS_AVAILABLE = False
    # Fallback if colorama is not installed
    class Fore:
        GREEN = RED = YELLOW = CYAN = MAGENTA = BLUE = ""
    class Style:
        BRIGHT = RESET_ALL = ""

from app.config import Config
from app.post_scheduler import PimpMyFeedScheduler
from app.content_generator import ContentGenerator
from app.social_media import PostDatabase


def print_banner():
    """Print the app banner"""
    banner = f"""
{Fore.MAGENTA}{Style.BRIGHT}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              🚀  PIMP MY FEED  🚀                         ║
║                                                           ║
║     Make Your Life Look More Amazing Than It Is!         ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
    """
    print(banner)


def print_status(scheduler: PimpMyFeedScheduler):
    """Print current status"""
    status = scheduler.get_status()

    print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{Style.BRIGHT}Status:{Style.RESET_ALL}")
    print(f"  Running: {Fore.GREEN if status['is_running'] else Fore.RED}"
          f"{status['is_running']}{Style.RESET_ALL}")
    print(f"  Platforms: {', '.join(status['platforms'])}")
    print(f"  Post Interval: {status['post_interval']}")
    print(f"  Total Posts: {status['total_posts']}")

    if status['next_run_time']:
        print(f"  Next Post: {status['next_run_time']}")

    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")


def run_interactive(scheduler: PimpMyFeedScheduler):
    """Run in interactive mode with menu"""
    print_banner()
    print(f"{Fore.GREEN}Starting in interactive mode...{Style.RESET_ALL}\n")

    while True:
        print(f"\n{Fore.CYAN}{Style.BRIGHT}Menu:{Style.RESET_ALL}")
        print(f"  {Fore.YELLOW}1.{Style.RESET_ALL} Start scheduler")
        print(f"  {Fore.YELLOW}2.{Style.RESET_ALL} Stop scheduler")
        print(f"  {Fore.YELLOW}3.{Style.RESET_ALL} Post now (manual)")
        print(f"  {Fore.YELLOW}4.{Style.RESET_ALL} View status")
        print(f"  {Fore.YELLOW}5.{Style.RESET_ALL} View recent posts")
        print(f"  {Fore.YELLOW}6.{Style.RESET_ALL} Generate sample post")
        print(f"  {Fore.YELLOW}7.{Style.RESET_ALL} Exit")

        choice = input(f"\n{Fore.GREEN}Enter choice: {Style.RESET_ALL}").strip()

        if choice == '1':
            scheduler.start()
            print(f"{Fore.GREEN}✓ Scheduler started!{Style.RESET_ALL}")

        elif choice == '2':
            scheduler.stop()
            print(f"{Fore.YELLOW}✓ Scheduler stopped{Style.RESET_ALL}")

        elif choice == '3':
            print(f"{Fore.CYAN}Generating and posting...{Style.RESET_ALL}")
            results = scheduler.post_now()
            for result in results:
                print(f"{Fore.GREEN}✓ Posted to {result['platform']}{Style.RESET_ALL}")
                print(f"  Content: {result['content']}")

        elif choice == '4':
            print_status(scheduler)

        elif choice == '5':
            db = PostDatabase()
            posts = db.get_recent_posts(limit=5)
            print(f"\n{Fore.CYAN}{Style.BRIGHT}Recent Posts:{Style.RESET_ALL}")
            if not posts:
                print(f"  {Fore.YELLOW}No posts yet{Style.RESET_ALL}")
            for post in posts:
                print(f"\n  {Fore.MAGENTA}[{post['posted_at']}]{Style.RESET_ALL}")
                print(f"  Platform: {post['platform']}")
                print(f"  Category: {post['category']}")
                print(f"  Content: {post['content']}")

        elif choice == '6':
            generator = ContentGenerator()
            post = generator.generate_post()
            print(f"\n{Fore.CYAN}{Style.BRIGHT}Sample Post:{Style.RESET_ALL}")
            print(f"  Category: {post['category']}")
            print(f"  Content: {post['content']}")

        elif choice == '7':
            print(f"\n{Fore.YELLOW}Stopping scheduler...{Style.RESET_ALL}")
            if scheduler.is_running:
                scheduler.stop()
            print(f"{Fore.GREEN}Goodbye!{Style.RESET_ALL}\n")
            sys.exit(0)

        else:
            print(f"{Fore.RED}Invalid choice{Style.RESET_ALL}")


def run_daemon(scheduler: PimpMyFeedScheduler):
    """Run in daemon mode (background)"""
    print_banner()
    print(f"{Fore.GREEN}Starting in daemon mode...{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Press Ctrl+C to stop{Style.RESET_ALL}\n")

    scheduler.start()
    print_status(scheduler)

    try:
        while True:
            time.sleep(60)  # Check every minute
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Stopping scheduler...{Style.RESET_ALL}")
        scheduler.stop()
        print(f"{Fore.GREEN}Goodbye!{Style.RESET_ALL}\n")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Pimp My Feed - Make your life look amazing on social media!"
    )
    parser.add_argument(
        '--daemon',
        action='store_true',
        help='Run in daemon mode (background)'
    )
    parser.add_argument(
        '--platforms',
        nargs='+',
        default=['mock'],
        help='Platforms to post to (default: mock)'
    )

    args = parser.parse_args()

    # Ensure directories exist
    Config.ensure_directories()

    # Initialize scheduler
    scheduler = PimpMyFeedScheduler(platforms=args.platforms)

    # Run in appropriate mode
    if args.daemon:
        run_daemon(scheduler)
    else:
        run_interactive(scheduler)


if __name__ == "__main__":
    main()
