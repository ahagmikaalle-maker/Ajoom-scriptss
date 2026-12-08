import os
import discord
from discord.ext import commands
from discord import ui

TOKEN = os.getenv("TOKEN")
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)
class TicketPanelView(ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @ui.button(label="فتح تذكرة", style=discord.ButtonStyle.green, custom_id="open_ticket_btn")
    async def open_ticket(self, interaction: discord.Interaction, button: ui.Button):
        guild = interaction.guild
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(
                view_channel=True,
                send_messages=True,
                read_message_history=True,
            ),
            guild.me: discord.PermissionOverwrite(
                view_channel=True,
                send_messages=True,
                read_message_history=True,
            ),
        }
        channel = await guild.create_text_channel(
            name=f"ticket-{interaction.user.name}",
            overwrites=overwrites,
        )
        await interaction.response.send_message(
            f"تم فتح التذكرة: {channel.mention}",
            ephemeral=True,
        )
        await channel.send(
            f"أهلاً {interaction.user.mention}، اكتب مشكلتك هنا وسيتم خدمتك."
        )


@bot.command(name="panel")
@commands.has_permissions(administrator=True)
async def send_panel(ctx):
    embed = discord.Embed(
        title="الدعم الفني - التذاكر",
        description="اضغط الزر لفتح تذكرة جديدة",
        color=discord.Color.blue(),
    )
    await ctx.send(embed=embed, view=TicketPanelView())
@bot.event
async def on_ready():
    bot.add_view(TicketPanelView())
    print(f"Bot logged in as {bot.user}")
TOKEN = os.getenv("TOKEN")
if not TOKEN:
    raise ValueError("TOKEN is missing")

time.sleep(15)
bot.run(TOKEN)


if not TOKEN:
    raise ValueError("TOKEN is missing")

bot.run(TOKEN)
