import discord
import os
from discord.ext import commands

# -------- INTENTS --------
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# -------- BOT READY --------
@bot.event
async def on_ready():
    print("Tazuna Hayakawa is online!")

# -------- WELCOME EMBED --------
@bot.event
async def on_member_join(member):
    channel = await bot.fetch_channel(1462541260182126654)

    embed = discord.Embed(
        title="🌸 Welcome to Tracen Academy 🌸",
        description=(
            f"Welcome, {member.mention}!\n\n"
            "You’ve just entered **Tracen Academy** for the very first time.\n"
            "From today onward, your journey as a **Trainer** begins.\n\n"
            "Train hard, run fast, and aim for the top ✨"
        ),
        color=0x5DADE2
    )

    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_footer(text="— Tazuna Hayakawa")

    await channel.send(embed=embed)

# -------- START BOT --------
bot.run(os.getenv("TOKEN"))
