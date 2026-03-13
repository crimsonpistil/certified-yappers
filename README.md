# Reveille — Daily Intel Brief Bot

A Discord bot that automatically generates and posts a military-style daily intelligence brief every morning, powered by Claude AI. Pulls from a curated list of RSS feeds covering U.S. military news, geopolitical developments, OSINT sources, and veteran affairs.

---

## Features

- **Automated daily brief** posted every morning at 0800 Eastern
- **AI-generated** intel-style formatting via the Anthropic Claude API
- **17 RSS sources** across mil/DoD, geopolitical, OSINT, cyber, and veteran affairs
- **`/brief`** — admin command to trigger a brief on demand
- **`/briefstatus`** — check how long until the next scheduled brief
- Automatically splits long briefs to respect Discord's 2000 character message limit

---

## Sample Output

```
═══════════════════════════════════════
🎺 REVEILLE — DAILY BRIEF
13 MARCH 2026 | 0800 EASTERN
═══════════════════════════════════════

EXECUTIVE SUMMARY
[2-3 sentence overview of the day's most significant developments]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 U.S. MILITARY & DoD
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• ...
• ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 GEOPOLITICAL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• ...
• ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 VETERAN AFFAIRS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• ...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ANALYST NOTE
[Closing observation or item to watch]
═══════════════════════════════════════
```

---

## Tech Stack

- **Python 3.11**
- **discord.py 2.x** — slash commands and task loops
- **Anthropic Claude API** — AI-generated brief formatting and summarization
- **feedparser** — RSS feed parsing
- **python-dotenv** — secure credential handling
- **Railway** — cloud hosting for 24/7 uptime
- **GitHub** — version control and auto-deploy pipeline

---

## RSS Sources

| Category | Sources |
|---|---|
|  U.S. Military / DoD | Defense One, Military Times, DoD News, Stars and Stripes, Defense News, Task & Purpose |
|  Geopolitical | Reuters World, BBC World, War on the Rocks, Foreign Policy, ISW, RAND Corporation |
|  OSINT & Intel | Bellingcat, The War Zone, Oryx |
|  Cyber / Defense Tech | Krebs on Security |
|  Veteran Affairs | VA News |

---

## Setup

### Prerequisites
- Python 3.10+
- A Discord bot token ([Discord Developer Portal](https://discord.com/developers/applications))
- An Anthropic API key ([console.anthropic.com](https://console.anthropic.com))

### 1. Clone the repo
```bash
git clone https://github.com/crimsonpistil/reveille.git
cd reveille
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment
Create a `.env` file in the project root:
```
DISCORD_TOKEN=your-discord-bot-token
ANTHROPIC_API_KEY=your-anthropic-api-key
```

### 4. Configure the bot
Open `bot.py` and update:
```python
BRIEF_CHANNEL_ID = 000000000000    # Right-click channel → Copy Channel ID
BRIEF_HOUR_UTC = 13                # 0800 Eastern Standard = 1300 UTC
```

### 5. Discord Developer Portal setup
- Enable **Server Members Intent** and **Message Content Intent**
- Invite with scopes: `bot`, `applications.commands`
- Bot permissions: `Send Messages`, `View Channels`, `Embed Links`

### 6. Run locally
```bash
python bot.py
```

---

## Cloud Deployment (Railway)

1. Push repo to GitHub
2. Connect to [Railway](https://railway.app) via **Deploy from GitHub**
3. Add environment variables in Railway's Variables tab:
   - `DISCORD_TOKEN`
   - `ANTHROPIC_API_KEY`
4. Railway auto-deploys on every `git push`

> No persistent volume needed — Reveille doesn't store data locally.

---

## Adding RSS Feeds

Open `bot.py` and add a new line to the `RSS_FEEDS` list:
```python
("Source Name", "https://the-rss-feed-url.com/feed"),
```

---

## Project Structure

```
reveille/
├── bot.py            # Main bot logic
├── requirements.txt  # Dependencies
├── .env              # Secret credentials (not committed)
├── .gitignore        # Excludes .env and cache files
└── README.md         # You are here lol
```

---

## Security Notes

- `.env` is excluded from version control via `.gitignore`
- All credentials are loaded from environment variables, never hardcoded
- No user data is collected or stored

---

## Cost

Reveille uses the Anthropic Claude API on a pay-as-you-go basis. A single daily brief costs approximately **$0.01–0.03** depending on headline volume — roughly **$0.30–$1.00/month**.

---

## License

MIT — free to use, modify, and deploy.
