import os
import discord
from discord.ext import commands

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.guilds = True
intents.guild_messages = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


class CloseTicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="إغلاق التذكرة", style=discord.ButtonStyle.danger, custom_id="close_ticket_btn")
    async def close_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_message("سيتم إغلاق التذكرة خلال ثوانٍ...", ephemeral=True)
        await interaction.channel.delete()
      class TicketPanelView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="فتح تذكرة", style=discord.ButtonStyle.primary, custom_id="open_ticket_btn")
    async def open_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        if guild is None:
            return

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
            guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
        }

        channel_name = f"ticket-{interaction.user.name}".lower().replace(" ", "-")
        ticket_channel = await guild.create_text_channel(name=channel_name, overwrites=overwrites)
      embed = discord.Embed(
            title="🎫 تذكرة دعم جديدة - NexTicket",
            description=f"أهلاً {interaction.user.mention}، اكتب استفسارك أو طلبك هنا وسيتم الرد عليك قريباً.",
            color=discord.Color.blurple(),
        )
        await ticket_channel.send(
            content=interaction.user.mention,
            embed=embed,
            view=CloseTicketView(),
        )
        await interaction.response.send_message(f"تم فتح تذكرتك: {ticket_channel.mention}", ephemeral=True)


@bot.event
async def on_ready():
    bot.add_view(TicketPanelView())
    bot.add_view(CloseTicketView())
    print(f"NexTicket is online as {bot.user}")


@bot.command(name="setup_ticket")
@commands.has_permissions(administrator=True)
async def setup_ticket(ctx: commands.Context):
    embed = discord.Embed(
        title="📩 نظام التذاكر | NexTicket",
        description="اضغط على الزر بالأسفل لفتح تذكرة خاصة للدعم أو الطلبات.",
        color=discord.Color.green(),
    )
    await ctx.send(embed=embed, view=TicketPanelView())


if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError("متغير البيئة TOKEN غير موجود! أضفه في إعدادات الاستضافة.")
    bot.run(TOKEN)
