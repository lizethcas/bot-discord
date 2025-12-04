import discord
from discord.ext import commands
from dotenv import load_dotenv

import os

load_dotenv()

token = os.getenv("TOKEN")


intents = discord.Intents.default()
intents.message_content = True 
intents.members = True 
intents.messages = True 

bot = commands.Bot(command_prefix="!", intents=intents)


    
@bot.event
async def on_member_join(member):
    canal = member.guild.system_channel
    if canal:
        await canal.send(f"""🙌 ¡Ey {member.mention}, qué bueno tenerte por aquí!

Este es un espacio lleno de gente que aprende, crea y comparte. 
Antes de empezar, cuéntanos un poco sobre ti para romper el hielo:

👉 ¿Cómo te gusta que te llamen?
👉 ¿Qué estás aprendiendo o qué te interesa?
👉 ¿Qué te motivó a unirte al servidor?

Nos encanta conocer a quienes llegan. ¡Te leemos! 🔥""")

@bot.event        
async def on_message(message):
    # No procesar mensajes del propio bot
    if message.author == bot.user:
        return
    
    # Procesar comandos de prefijo
    await bot.process_commands(message)
    
    # Procesar mensajes que no son comandos
    if "aprendiendo" in message.content.lower() or "aprender a programar" in message.content.lower():
        await message.channel.send("¡Hola! ¿Cómo estás? Aquí tienes una alternativa para aprender desde cero y con una guía personalizada")
    elif "hola" in message.content.lower() and not message.content.startswith('!'):
        await message.channel.send(f"""<:aaawww:1445950147904143504> ¡Ey {message.author.mention}, qué bueno tenerte por aquí!
Recuerda que puedes usar el comando !reto para obtener el reto del día.
¿Qué novedades tienes hoy? <:firedrop:1445949094739705918>""")

@bot.command()
async def reto(ctx):
    """Envía el reto del Barista 007"""
    
    
    embed = discord.Embed(
        title="Reto Barista 007 – \"Agente con Cafeína\"",
        description="",
        color=0x5865F2  
    )
   
    embed.set_footer(
        text="Dificultad: ⭐⭐⭐",
    )
    
    historia = """📋 **Historia**
Hay un rumor en la Mafia del Café:
Uno de los Cosechadores es un infiltrado 🥷

Nadie sabe quién.
Pero esta mañana, el Barista encontró una lista con nombres y códigos, y una única instrucción:

*"Uno de estos agentes tiene un código que termina en 007. Ese es nuestro topo."*

*"Filtra. Localiza. Pero no digas nada.
Si nos equivocamos... el Espresso de Medianoche será tu última taza"* ⚠️"""
    
    embed.add_field(name="", value=historia, inline=False)
    
    mision = """🎯 **Tu misión** 🎯
Tienes una lista de agentes en forma de diccionarios:"""
    
    embed.add_field(name="", value=mision, inline=False)
    
    codigo = """```js
agentes = [
    {"nombre": "Lucía", "codigo": "XKJ-019"},
    {"nombre": "Julián", "codigo": "AK-007"},
    {"nombre": "René", "codigo": "FLX-541"},
    {"nombre": "Eva", "codigo": "BT-007"}
]
```"""
    
    embed.add_field(name="", value=codigo, inline=False)
    
    instrucciones = """Recorre esta lista 🔍

Imprime el nombre de los agentes cuyo código termina en "007".

Debe imprimirse así:
```
💀 Infiltrado detectado: Julián
```"""
    
    embed.add_field(name="", value=instrucciones, inline=False)
    
    await ctx.send(embed=embed)

@bot.command()
async def ingredientes(ctx):
    """Envía el reto de ingredientes"""
    
    embed = discord.Embed(
        title="Reto Barista 008 – \"El Último Sorbo\"",
        color=0x5865F2
    )
    
    historia = """📋 **Historia**
Uno de los Cosechadores del Grano irrumpe por la puerta, mojado hasta los calcetines, agitando una hoja de papel empapada como si trajera los planos para detener el fin del mundo

— ¡Pedido urgente para el Consejo de los Ocho! — grita, antes de resbalarse en una cáscara de plátano y desaparecer detrás del mostrador.

Miras la lista que dejó: 🗒️"""
    
    embed.add_field(name="", value=historia, inline=False)
    
    codigo = """```python
ingredientes = ["leche", "canela", "mostaza", "café", 
                "kétchup", "cacao", "ajo", "espresso"]
```"""
    
    embed.add_field(name="", value=codigo, inline=False)
    
    contexto = """El Maestro Tostador aparece con ojeras, una taza en la mano y paciencia agotada:
— Aprende algo, mafioso... 🤦
— Filtra esa lista. Solo deja lo que se pueda tomar sin vomitar
— La última vez que alguien puso mostaza en un expreso... el barista empezó a tener visiones 👁️"""
    
    embed.add_field(name="", value=contexto, inline=False)
    
    mision = """💡 **Tu misión**
Recorre la lista de ingredientes.

Imprime solo los ingredientes permitidos:
"leche", "café", "cacao", "espresso"

Cada uno debe imprimirse en una línea distinta

No modifiques la lista original

💡 **Output esperado:**
```
leche
café
cacao
espresso
```

**Dificultad:** 🍒🍒🍒🍒🍒🍒🍒🍒"""
    
    embed.add_field(name="", value=mision, inline=False)
    
    await ctx.send(embed=embed)


try:
    print("🤖 Bot iniciando...")
    bot.run(token)
except Exception as e:
    print(f"❌ Error al iniciar el bot: {e}")