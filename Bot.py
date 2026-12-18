
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"👻 Ghost AI conectado: {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.channel.name == "asistente-ia":
        await message.reply("¡Hola! Soy Ghost AI 👻")

    await bot.process_commands(message)

bot.run("TU_TOKEN")
