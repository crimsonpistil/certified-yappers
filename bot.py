import discord
from discord.ext import commands
from discord import app_commands
import json
import os
from datetime import datetime, timezone, timedelta
import asyncio
from dotenv import load_dotenv

# Load token from .env file
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# ── Configuration ──────────────────────────────────────────────────────────────
MESSAGES_FILE = "/data/messages.json"

# Channels to exclude from tracking
EXCLUDED_CHANNEL_IDS = {
    1240712229574414426,  # 📃・cathys-stupid-word-game
    1319333268935413892,  # 🐦・birdle-is-the-wordle
    682581949516349450,   # 🤖・bot-commands
    1134267928473251900,  # 🧮・counting
}

# ── Bot setup ──────────────────────────────────────────────────────────────────
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ── Message tracking helpers ───────────────────────────────────────────────────
def load_messages() -> list:
    if os.path.exists(MESSAGES_FILE):
        with open(MESSAGES_FILE, "r") as f:
            return json.load(f)
    return []

def save_messages(data: list):
    os.makedirs(os.path.dirname(MESSAGES_FILE), exist_ok=True)
    with open(MESSAGES_FILE, "w") as f:
        json.dump(data, f, indent=2)

def prune_old_messages(data: list) -> list:
    """Remove messages older than 30 days."""
    cutoff = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
    return [m for m in data if m["timestamp"] >= cutoff]

# ── Events ─────────────────────────────────────────────────────────────────────
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user} ({bot.user.id})")
    try:
        synced = await bot.tree.sync()
        print(f"✅ Synced {len(synced)} slash command(s)")
    except Exception as e:
        print(f"❌ Failed to sync commands: {e}")

@bot.event
async def on_message(message: discord.Message):
    # Ignore bots and excluded channels
    if message.author.bot:
        return
    if message.channel.id in EXCLUDED_CHANNEL_IDS:
        return

    data = load_messages()
    data = prune_old_messages(data)
    data.append({
        "user_id": str(message.author.id),
        "timestamp": message.created_at.isoformat()
    })
    save_messages(data)

    await bot.process_commands(message)

# ── Slash Commands ─────────────────────────────────────────────────────────────
@bot.tree.command(name="toptalkers", description="See the top 10 most active members over the last 30 days")
async def toptalkers(interaction: discord.Interaction):
    await interaction.response.defer()

    data = load_messages()
    data = prune_old_messages(data)

    # Count messages per user
    counts = {}
    for entry in data:
        uid = entry["user_id"]
        counts[uid] = counts.get(uid, 0) + 1

    if not counts:
        await interaction.followup.send("No message data yet — check back after some activity!", ephemeral=True)
        return

    # Sort by count descending, take top 10
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:10]

    medals = ["🥇", "🥈", "🥉"]
    lines = []
    for i, (uid, count) in enumerate(sorted_counts):
        member = interaction.guild.get_member(int(uid))
        name = member.display_name if member else f"Unknown ({uid})"
        prefix = medals[i] if i < 3 else f"**{i+1}.**"
        lines.append(f"{prefix} **{name}** — {count:,} message{'s' if count != 1 else ''}")

    embed = discord.Embed(
        title="🏆 Certified Yappers — Last 30 Days",
        description="\n".join(lines),
        color=discord.Color.gold()
    )
    embed.set_footer(text="Excludes game & bot channels • Updates in real time")
    await interaction.followup.send(embed=embed)

# ── Run ────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    if not TOKEN:
        raise ValueError("DISCORD_TOKEN not found! Make sure your .env file exists and has DISCORD_TOKEN=your-token")
    bot.run(TOKEN)