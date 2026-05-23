from telegram import (
    Update
)

from telegram.ext import (
    ContextTypes
)


# =====================================================
# START COMMAND
# =====================================================

async def start_command(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    text = (

        "🏏 Welcome to CricVerse V2!\n\n"

        "Create realistic hand cricket matches "
        "with hidden bowling, commentary, "
        "scoreboards and media.\n\n"

        "📌 Commands:\n\n"

        "/create_match - Create new match\n"
        "/joinA - Join Team A\n"
        "/joinB - Join Team B\n"
        "/batters - Show batting lineup\n"
        "/bowlers - Show bowling lineup\n"
        "/score - Match scoreboard\n"
        "/end - End current match"

    )

    await update.message.reply_text(
        text
    )