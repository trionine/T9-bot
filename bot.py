import discord
import os
from discord.ext import commands
from keep_alive import keep_alive
from dotenv import load_dotenv

# Load variables from the .env file
load_dotenv()

# Fetch credentials from environment variables
TOKEN = os.environ.get("TOKEN")
CHANNEL_ID = int(os.environ.get("CHANNEL_ID")) 

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    
    # Find the voice channel
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        # Connect to the channel
        vc = await channel.connect()
        
        # Play the audio file on an infinite loop using FFmpeg
        audio_source = discord.FFmpegPCMAudio("audio.mp3", options="-stream_loop -1")
        
        if not vc.is_playing():
            vc.play(audio_source)
            print("Playing Cogwork Core OST on loop.")
    else:
        print("Could not find the Voice Channel. Check your CHANNEL_ID.")

# Start the web server for UptimeRobot
keep_alive()

# Run the bot
bot.run(TOKEN)