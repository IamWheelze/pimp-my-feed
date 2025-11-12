"""
Content generation engine for creating fake, over-the-top social media posts
"""
import json
import random
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

from app.config import Config


class ContentGenerator:
    """Generates fake social media content to make life look amazing"""

    def __init__(self):
        self.templates = self._load_templates()
        self.categories = list(self.templates.keys())

    def _load_templates(self) -> Dict[str, List[str]]:
        """Load post templates from JSON file"""
        template_file = Config.TEMPLATES_DIR / "post_templates.json"

        if not template_file.exists():
            return {
                "achievements": ["Just achieved something amazing! #success"],
                "luxury": ["Living my best life! #blessed"]
            }

        with open(template_file, 'r', encoding='utf-8') as f:
            return json.load(f)

    def generate_post(self, category: Optional[str] = None) -> Dict[str, str]:
        """
        Generate a random fake post

        Args:
            category: Specific category to generate from, or random if None

        Returns:
            Dict with 'content', 'category', and 'timestamp'
        """
        if category and category in self.categories:
            selected_category = category
        else:
            selected_category = random.choice(self.categories)

        # Get random post from category
        posts = self.templates[selected_category]
        content = random.choice(posts)

        # Add some variety by optionally adding extra emojis or enthusiasm
        content = self._add_flair(content)

        return {
            "content": content,
            "category": selected_category,
            "timestamp": datetime.now().isoformat(),
            "platform": "mock"  # Will be replaced with actual platform
        }

    def _add_flair(self, content: str) -> str:
        """
        Randomly add extra flair to posts to make them more over-the-top
        """
        flair_options = [
            lambda c: c,  # No change
            lambda c: c + " 🔥",
            lambda c: c + " ✨",
            lambda c: c + " 🙌",
            lambda c: "✨ " + c,
            lambda c: c.replace("!", "!!"),
            lambda c: c + " #goals #winning",
        ]

        # 30% chance to add flair
        if random.random() < 0.3:
            flair_func = random.choice(flair_options)
            return flair_func(content)

        return content

    def generate_ai_post(self, prompt: Optional[str] = None) -> Dict[str, str]:
        """
        Generate post using AI (OpenAI or Anthropic)

        Args:
            prompt: Custom prompt for AI generation

        Returns:
            Dict with generated content
        """
        if not Config.USE_AI:
            # Fall back to templates if AI is not enabled
            return self.generate_post()

        # Placeholder for AI integration
        # Users can implement their own AI logic here

        if Config.OPENAI_API_KEY:
            return self._generate_with_openai(prompt)
        elif Config.ANTHROPIC_API_KEY:
            return self._generate_with_anthropic(prompt)
        else:
            # No API key configured, use templates
            return self.generate_post()

    def _generate_with_openai(self, prompt: Optional[str]) -> Dict[str, str]:
        """Generate content using OpenAI API (placeholder)"""
        # TODO: Implement OpenAI integration
        # Uncomment and implement when openai package is installed

        # import openai
        # openai.api_key = Config.OPENAI_API_KEY
        #
        # default_prompt = (
        #     "Generate a fake, over-the-top social media post that makes "
        #     "someone's life look incredibly amazing. Include emojis and hashtags. "
        #     "Be creative and humorous."
        # )
        #
        # response = openai.ChatCompletion.create(
        #     model="gpt-3.5-turbo",
        #     messages=[{"role": "user", "content": prompt or default_prompt}]
        # )
        #
        # return {
        #     "content": response.choices[0].message.content,
        #     "category": "ai_generated",
        #     "timestamp": datetime.now().isoformat(),
        #     "platform": "mock"
        # }

        return self.generate_post()

    def _generate_with_anthropic(self, prompt: Optional[str]) -> Dict[str, str]:
        """Generate content using Anthropic API (placeholder)"""
        # TODO: Implement Anthropic integration
        # Uncomment and implement when anthropic package is installed

        # import anthropic
        # client = anthropic.Anthropic(api_key=Config.ANTHROPIC_API_KEY)
        #
        # default_prompt = (
        #     "Generate a fake, over-the-top social media post that makes "
        #     "someone's life look incredibly amazing. Include emojis and hashtags. "
        #     "Be creative and humorous."
        # )
        #
        # message = client.messages.create(
        #     model="claude-3-sonnet-20240229",
        #     max_tokens=150,
        #     messages=[{"role": "user", "content": prompt or default_prompt}]
        # )
        #
        # return {
        #     "content": message.content[0].text,
        #     "category": "ai_generated",
        #     "timestamp": datetime.now().isoformat(),
        #     "platform": "mock"
        # }

        return self.generate_post()

    def get_categories(self) -> List[str]:
        """Get list of available content categories"""
        return self.categories
