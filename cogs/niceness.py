from discord.ext import commands
from openai import OpenAI
import discord
import random
import os


class Niceness(commands.Cog):

    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.client = OpenAI(api_key=os.getenv("OPENAI_TOKEN"))
        self.nice_role = None
        self.rude_role = None

        with open("instructions/instructions.txt", "r") as instructions_file:
            self.instructions = instructions_file.read()

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if self.rude_role is None or self.nice_role is None:
            guild = self.bot.get_guild(880128434695733340)
            self.rude_role = guild.get_role(1166087881211772958)
            self.nice_role = guild.get_role(1166091665627426857)

        # User has I like privacy role and does not get their messages relayed to chatgpt
        if message.author.get_role(1580642953645400207):
            return

        if message.author.bot:
            return

        response = self.client.responses.create(
            model="gpt-5.4-nano",
            instructions=self.instructions,
            input=message.content
        ).output_text

        print(f"Message was send by {message.author.display_name} with status {response}")

        if response == "reset":
            await message.author.remove_roles(self.rude_role)
        elif response == "rude":
            await message.author.remove_roles(self.nice_role)
            await message.author.add_roles(self.rude_role)
            rude_message_replies = [
                "{user}, that was some dickhead behavior. Apologize, or keep walking around with that ugly-ass color on your name. Honestly, it matches your personality.",
                "Hey {user}, nice job being a jackass. Say sorry to get rid of that shitty color on your name, or keep it and let everyone know exactly who you are.",
                "{user}, did you leave your manners at the door? Apologize, or enjoy that vomit-colored name. Your call, champ.",
                "Congrats, {user}, your name looks like absolute ass now, and you earned it. Type a real apology to fix it, or keep it as a badge of shame.",
                "Rude as hell, and not even in a funny way, {user}. Apologize if you want that hideous color gone. If not, enjoy looking like a dumbass.",
                "Listen, {user}, we have rules here. Apologize, or stay stuck with that eyesore of a name color. I don't give a shit which you pick.",
                "Oh, look at you, {user}, big tough guy typing mean things. Say sorry, or keep that fugly color forever. Either way, you're still an idiot.",
                "{user}, your behavior was garbage, and so is the color of your name. Apologize to fix one of those. The other one's on you.",
                "Damn, {user}, who raised you? Give a real apology to ditch that god-awful name color. Otherwise it's yours to keep, you absolute muppet.",
                "Bold move being a dick in here, {user}. Apologize and we'll fix that ugly-ass color on your name. Don't, and wear it proudly, buttercup."
            ]
            await message.reply(random.choice(rude_message_replies).replace("{user}", message.author.mention))
        elif response == "nice":
            await message.author.remove_roles(self.rude_role)
            await message.author.add_roles(self.nice_role)


async def setup(client):
    await client.add_cog(Niceness(client))