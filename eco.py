from dotenv import load_dotenv
import os
from discord.ext import commands
import discord
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)



@bot.command()
async def hola(ctx):
    await ctx.send("¡Hola pequeño héroe, listo para salvar el mundo? ")

@bot.command()
async def tip(ctx):
    tips = [
        " Apaga la luz cuando salgas de una habitación.",
        " Cierra el grifo mientras te cepillas los dientes.",
        "Separa la basura para reciclar correctamente.",
        " No arrojes basura al suelo, el planeta necesita estar limpio.",
        " Cuida los árboles, ellos nos dan aire puro.",
        " Desconecta los aparatos que no estés usando.",
        " Camina o usa la bici cuando puedas, ¡es divertido y ayuda al planeta!"
    ]
    await ctx.send(random.choice(tips))

@bot.command()
async def reto(ctx):
    retos = [
        " **Reto:** Hoy recoge 5 pedacitos de basura en la calle (con cuidado).",
        " **Reto:** Usa una botella reutilizable durante todo el día.",
        " **Reto:** Apaga 3 aparatos que no estés usando.",
        " **Reto:** Dile a un amigo un tip para cuidar el planeta."
    ]
    await ctx.send(random.choice(retos))

@bot.command()
async def ayuda(ctx):
    await ctx.send(" **Comandos del bot:**\n"
                   "→ `!hola` — El bot te saluda.\n"
                   "→ `!tip` — Te doy un consejo para cuidar el planeta.\n"
                   "→ `!reto` — Te doy un reto ecológico divertido.\n"
                   "→ `!ayuda` — Muestra todos los comandos.")
    


load_dotenv()
token = os.getenv("TOKEN")
bot.run(token)