import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

def gen_pass(pass_length):
    elements = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+-/*!&$#?=@<>"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password


@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    async def hello(ctx):
        await ctx.send(f'Olá, {ctx.author.display_name}!')
    


async def pasw(ctx, tamanho: int = 10):
    if tamanho >= 6 and tamanho <= 20:
        await ctx.send(gen_pass(tamanho))
    else:
        await ctx.send("A senha deve ter entre 6 e 20 caracteres!")

bot.run("")
