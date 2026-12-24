import os
import random
import discord
from discord.ext import commands

# Uprawnienia (Intents) - wymagane do odczytu treści wiadomości
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Bot został uruchomiony jako {bot.user}!")


@bot.event
async def on_message(message):
    # Ignorujemy wiadomości od samego bota
    if message.author == bot.user:
        return

    # Reakcja tylko na kanale o nazwie "chat"
    if getattr(message.channel, "name", None) == "chat":
        tresc = message.content.lower()

        powitania = ["cześć", "czesc", "hej", "siema", "elo", "witam", "dzień dobry"]
        odpowiedzi = [
            f"Cześć {message.author.mention}! Jak mija dzień?",
            f"Hej {message.author.mention}! Miło Cię widzieć.",
            f"Siema {message.author.mention}!",
        ]

        if any(slowo in tresc for slowo in powitania):
            await message.channel.send(random.choice(odpowiedzi))
        elif "co tam" in tresc or "co u ciebie" in tresc:
            await message.channel.send("U mnie wszystko świetnie, dzięki że pytasz! A u Ciebie?")

    await bot.process_commands(message)


def main():
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("Brak zmiennej środowiskowej DISCORD_TOKEN!")
    bot.run(token)


if __name__ == "__main__":
    main()