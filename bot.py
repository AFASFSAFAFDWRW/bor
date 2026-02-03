import discord
from discord.ext import tasks, commands
import sqlite3
import os

# --- НАСТРОЙКИ (БЕРЕМ ИЗ СИСТЕМЫ) ---
TOKEN = os.getenv('DISCORD_TOKEN') # Теперь токена в коде нет!
GUILD_ID = 1468002775471226896 

basedir = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(basedir, 'court.db')

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

# ... весь остальной код ниже остается без изменений ...