# -import requests
import asyncio
import os
from discord.ext import commands

DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN")
ATERNOS_TOKEN = os.environ.get("ATERNOS_TOKEN")
SERVER_ID = os.environ.get("SERVER_ID")

bot = commands.Bot(command_prefix="!", intents=commands.Intents.all())

def get_status():
    r = requests.get(
        f"https://aternos.org/api/servers/{SERVER_ID}",
        headers={"Authorization": f"Bearer {ATERNOS_TOKEN}"}
    )
    return r.json()

def start_server():
    requests.post(
        f"https://aternos.org/api/servers/{SERVER_ID}/power",
        headers={"Authorization": f"Bearer {ATERNOS_TOKEN}"},
        json={"signal": "start"}
    )

@bot.command()
async def start(ctx):
    data = get_status()
    if data.get("status") == "online":
        await ctx.send("Сервер онлайн, можете играть.")
        return

    await ctx.send("Сервер запускается, подождите...")
    start_server()

    for _ in range(18):
        await asyncio.sleep(10)
        data = get_status()
        if data.get("status") == "online":
            await ctx.send("Сервер онлайн, можете играть.")
            return

    await ctx.send("Запуск занял слишком много времени.")

@bot.command()
async def server(ctx):
    data = get_status()
    status = data.get("status")
    players = data.get("players", {}).get("online", 0)
    address = data.get("address")

    await ctx.send(
        f"Статус: {status}\n"
        f"IP: {address}\n"
        f"Port: 19132\n"
        f"Игроков онлайн: {players}"
    )

bot.run(DISCORD_TOKEN)
