# 🚀 Pimp My Feed

**Make Your Life Look More Amazing Than It Actually Is!**

A satirical app that runs in the background, automatically generating and "posting" fake, over-the-top, highly engaging content to make your social media presence look absolutely incredible. Because who needs reality when you can have the illusion of success?

## ⚠️ Disclaimer

This is a **satirical/parody project** meant for entertainment and social commentary on social media culture. By default, it runs in **mock mode** and doesn't actually post to real social media accounts. Use responsibly and ethically!

## ✨ Features

- 🎭 **Fake Content Generation**: Creates over-the-top posts about achievements, luxury, social connections, wellness, and more
- ⏰ **Background Scheduler**: Automatically generates and posts at random intervals
- 🎨 **Multiple Categories**:
  - Achievements (promotions, awards, publications)
  - Luxury lifestyle (private jets, exotic locations, supercars)
  - Social connections (celebrities, VIPs, exclusive events)
  - Wellness & fitness (retreats, transformations, cleanses)
  - Intellectual pursuits (books, TEDx talks, patents)
  - Philanthropy (donations, foundations, impact)
  - Relationships (engagements, anniversaries, dream homes)
  - Random flexes (side hustles, follower counts, press features)
- 🤖 **AI Integration Ready**: Optional OpenAI or Anthropic API support for even more creative posts
- 📊 **Post Tracking**: SQLite database to track all generated content
- 🎯 **Multi-Platform Framework**: Easily extensible to real social media APIs

## 🎯 Installation

### Prerequisites

- Python 3.8+
- pip

### Setup

1. **Clone the repository**
   ```bash
   cd pimp-my-feed
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the app** (optional)
   ```bash
   cp .env.example .env
   # Edit .env with your preferences
   ```

## 🚀 Usage

### Interactive Mode (Recommended)

Run the app with an interactive menu:

```bash
python main.py
```

Menu options:
1. Start scheduler - Begin automatic posting
2. Stop scheduler - Pause automatic posting
3. Post now - Manually trigger a post
4. View status - Check scheduler status
5. View recent posts - See your fake content history
6. Generate sample post - Preview without posting
7. Exit - Stop and quit

### Daemon Mode

Run in the background:

```bash
python main.py --daemon
```

Press `Ctrl+C` to stop.

### Specify Platforms

By default, runs in mock mode (no real posting):

```bash
python main.py --platforms mock
```

When you're ready for real integrations:

```bash
python main.py --platforms twitter instagram facebook
```

## ⚙️ Configuration

Edit `.env` to customize behavior:

```bash
# Posting Schedule (in minutes)
POST_INTERVAL_MIN=60      # Minimum time between posts
POST_INTERVAL_MAX=240     # Maximum time between posts

# Content Generation
USE_AI=false              # Use AI for content generation
OPENAI_API_KEY=           # Your OpenAI API key (optional)
ANTHROPIC_API_KEY=        # Your Anthropic API key (optional)

# App Settings
DEBUG=true                # Enable debug logging
TIMEZONE=UTC              # Your timezone
```

## 📁 Project Structure

```
pimp-my-feed/
├── app/
│   ├── __init__.py
│   ├── config.py              # Configuration management
│   ├── content_generator.py  # Fake content generation
│   ├── post_scheduler.py     # Background scheduling
│   └── social_media.py       # Social media integrations
├── templates/
│   └── post_templates.json   # Pre-made post templates
├── database/
│   └── posts.db              # SQLite database (auto-created)
├── main.py                   # Main entry point
├── requirements.txt
├── .env.example
└── README.md
```

## 🎨 Content Categories

The app generates fake posts in these categories:

- **Achievements**: Promotions, deals, books, awards
- **Luxury**: Exotic travel, supercars, private jets
- **Social**: Celebrity encounters, VIP events, exclusive access
- **Wellness**: Meditation retreats, fitness transformations
- **Intellectual**: Book reading, TEDx talks, patents
- **Philanthropy**: Donations, foundations, impact
- **Relationships**: Engagements, anniversaries, homes
- **Random Flex**: Side hustles, follower milestones, press

## 🤖 AI Integration (Optional)

To use AI-generated content:

1. **Uncomment AI dependencies** in `requirements.txt`:
   ```
   openai==1.12.0
   # or
   anthropic==0.18.1
   ```

2. **Install the package**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set your API key** in `.env`:
   ```bash
   USE_AI=true
   OPENAI_API_KEY=your_key_here
   # or
   ANTHROPIC_API_KEY=your_key_here
   ```

4. **Implement the API call** in `app/content_generator.py` (see comments in code)

## 🔌 Real Social Media Integration

By default, the app runs in **mock mode** and doesn't post to real social media. To enable real posting:

1. **Get API credentials** for your chosen platforms
2. **Add credentials** to `.env` file
3. **Implement the API calls** in `app/social_media.py`:
   - `TwitterPoster`
   - `InstagramPoster`
   - `FacebookPoster`
4. **Run with real platforms**:
   ```bash
   python main.py --platforms twitter instagram
   ```

## 📊 Database

All generated posts are stored in `database/posts.db` (SQLite).

View posts:
- Use the interactive menu (option 5)
- Or query directly:
  ```bash
  sqlite3 database/posts.db "SELECT * FROM posts ORDER BY posted_at DESC LIMIT 10;"
  ```

## 🎭 Example Posts

Here are some gems the app generates:

- "Just closed a $10M deal! 💰 Hard work pays off. #blessed #entrepreneur #success"
- "Weekend vibes at the Maldives 🏝️ Sometimes you just need to unplug #luxury #paradise"
- "30-day meditation retreat in Tibet complete 🧘 Found my inner peace #mindfulness #spiritual"
- "Gave a TEDx talk today! Honored to share my insights 🎤 #publicspeaking #ideas"
- "Just donated $100k to charity! Giving back feels amazing ❤️ #philanthropy"

## 🛠️ Development

### Adding New Post Templates

Edit `templates/post_templates.json` to add your own categories and posts:

```json
{
  "new_category": [
    "Your fake post here! #hashtags #winning",
    "Another over-the-top post 🚀 #goals"
  ]
}
```

### Customizing Posting Frequency

Adjust in `.env`:
- `POST_INTERVAL_MIN`: Minimum minutes between posts
- `POST_INTERVAL_MAX`: Maximum minutes between posts

The app randomly chooses an interval in this range for natural variation.

## ⚠️ Legal & Ethical Considerations

- **DO NOT** use this to deceive people or commit fraud
- **DO NOT** post false information that could harm others
- **DO** use this for entertainment, satire, or social commentary
- **DO** inform people if you're using this app
- **DO** check the terms of service of any social media platforms before posting

## 🤝 Contributing

This is a satirical project, but contributions are welcome!

Ideas for expansion:
- More creative post templates
- Image generation (for Instagram)
- More social media platforms
- Advanced AI prompts
- Post analytics/statistics
- Web dashboard
- Mobile app

## 📝 License

This project is for educational and entertainment purposes. Use responsibly!

## 🎉 Credits

Created for those who want to satirize social media culture and the pressure to present a perfect life online.

Remember: **Real life is better than fake internet points!**

---

*"Fake it 'til you make it, but maybe don't fake it on social media."* - Ancient Internet Wisdom
