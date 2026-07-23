import random
from Edad import calcular_edad
from SOS import get_password
import discord
from discord.ext import commands

intent = discord.Intents.default()
intent.message_content = True

harvis = commands.Bot(command_prefix="!", intents=intent)


@harvis.event
async def on_ready():
    print("Bot en linea ve a discord para usarlo")


@harvis.command()
async def hola(ctx):
    await ctx.send("Hola, soy Jarvis tu Bot de Discord!")

@harvis.command()
async def gringos(ctx):
    await ctx.send("Los gringos no saben cocinar :v")

@harvis.command()
async def carita(ctx):
    await ctx.send("9_9")

@harvis.command()
async def password(ctx, longitud: int = 8):
    await ctx.send("Ingresa la longitud de tu contrasena")
    def verificar(mensaje):
        return mensaje.author == ctx.author and mensaje.channel == ctx.channel
    mensaje = await harvis.wait_for("message", check=verificar, timeout=50)
    longuitud = int(mensaje.content)
    await ctx.send(f"Su contrasena generada es: {get_password(longuitud)}")

@harvis.command()
async def Edad(ctx, año_nacimiento: int):
    edad = calcular_edad(año_nacimiento)
    await ctx.send(f"Tu edad aproximada es: {edad} años")


@harvis.command(description='For when you wanna settle the score some other way')
async def choose(ctx, *choices: str):
    """Chooses between multiple choices."""
    await ctx.send(random.choice(choices))

@harvis.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)

@harvis.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')


@harvis.group()
async def cool(ctx):
    """Says if a user is cool.
    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')

@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Yes, the bot is cool.')

harvis.run("No")