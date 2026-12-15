import discord
from discord.ext import commands

# Configuración de permisos (Intents)
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Token del bot (Recuerda eliminarlo y restablecerlo antes de subir a GitHub)
TOKEN = "TU_TOKEN_AQUI"
@bot.event
async def on_ready():
    print(f"✅ Bot conectado exitosamente como {bot.user}")
    print("Módulo de notificaciones Discord - Responsable: Renatta Araujo Damian")
    print("Escribe '!alerta' en el canal #general de Discord para enviar la notificación.")

@bot.command(name="alerta")
async def enviar_alerta(ctx):
    embed = discord.Embed(
        title="🚨 Sistema de Alertas - Proyecto UNH",
        description="Notificación automática generada desde el módulo de integración con Discord.",
        color=discord.Color.blue()
    )
    embed.add_field(name="Estado del Sistema", value="Operativo (Conexión exitosa)", inline=False)
    embed.add_field(name="Módulo", value="Notificaciones Discord", inline=True)
    embed.add_field(name="Responsable", value="Renatta Araujo Damian", inline=True)
    embed.set_footer(text="Proyecto UNH • Integración Python + Discord")
    
    await ctx.send(embed=embed)

if __name__ == "__main__":
    bot.run(TOKEN)