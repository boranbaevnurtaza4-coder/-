import asyncio
import os
import socket
from discord.ext import commands

DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN")

# ДАННЫЕ ТВОЕГО СЕРВЕРА
SERVER_IP = "Nured.aternos.me"
SERVER_PORT = 29009
START_LINK = "https://aternos.org/server/"

bot = commands.Bot(command_prefix="!", intents=commands.Intents.all())

def bedrock_ping(ip, port, timeout=3):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(timeout)
        s.sendto(b"\x01", (ip, port))
        data, _ = s.recvfrom(1024)
        return True
    except:
        return False
    finally:
        try:
            s.close()
        except:
            pass

@bot.command()
async def start(ctx):
    await ctx.send(
        f"Если сервер оффлайн — нажмите для запуска:\n{START_LINK}"
    )

@bot.command()
async def server(ctx):
    online = bedrock_ping(SERVER_IP, SERVER_PORT)
    status = "онлайн" if online else "оффлайн"
    await ctx.send(
        f"Статус: {status}\n"
        f"IP: {SERVER_IP}\n"
        f"Port: {SERVER_PORT}"
    )

bot.run(DISCORD_TOKEN)
