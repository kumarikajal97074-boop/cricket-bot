from telegram import (

    Update,

    InlineKeyboardButton,
    InlineKeyboardMarkup

)

from telegram.ext import (
    ContextTypes
)

from game.state import (

    create_match,
    get_match,

    create_player,
    add_player_to_team,

    find_player

)


# =====================================================
# BUILD LOBBY
# =====================================================

def build_lobby_text(match):

    text = (

        "🏏 CRICVERSE MATCH LOBBY\n\n"

        f"👑 Host: "
        f"{match['host_name']}\n\n"

        "━━━━━━━━━━━━━━\n\n"

        "🔵 TEAM A\n"

    )

    # TEAM A

    if match["team_a"]:

        for player in match["team_a"]:

            text += (

                f"{player['number']}. "
                f"{player['name']}\n"

            )

    else:

        text += "No players\n"

    # TEAM B

    text += "\n🔴 TEAM B\n"

    if match["team_b"]:

        for player in match["team_b"]:

            text += (

                f"{player['number']}. "
                f"{player['name']}\n"

            )

    else:

        text += "No players\n"

    text += (

        "\n━━━━━━━━━━━━━━\n\n"

        "📌 Join Teams:\n"

        "/joinA\n"
        "/joinB"

    )

    return text


# =====================================================
# UPDATE LOBBY
# =====================================================

async def update_lobby(

    context,
    match

):

    text = build_lobby_text(
        match
    )

    keyboard = None

    # MINIMUM PLAYERS?

    if (

        len(match["team_a"]) >= 2

        and

        len(match["team_b"]) >= 2

        and

        not match["captain_a"]

        and

        not match["captain_b"]

    ):

        keyboard = [

            [

                InlineKeyboardButton(

                    "👑 Become Captain A",

                    callback_data="captain_a"

                )

            ],

            [

                InlineKeyboardButton(

                    "👑 Become Captain B",

                    callback_data="captain_b"

                )

            ]

        ]

    reply_markup = None

    if keyboard:

        reply_markup = InlineKeyboardMarkup(
            keyboard
        )

    try:

        await context.bot.edit_message_text(

            chat_id=match["chat_id"],

            message_id=match[
                "lobby_message_id"
            ],

            text=text,

            reply_markup=reply_markup

        )

    except Exception as e:
         print(e)


# =====================================================
# CREATE MATCH
# =====================================================

async def create_match_command(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    chat_id = update.effective_chat.id

    user = update.effective_user

    # EXISTING MATCH

    existing = get_match(
        chat_id
    )

    if existing and not existing["ended"]:

        await update.message.reply_text(

            "❌ Match already active."

        )

        return

    # CREATE

    match = create_match(

        chat_id,
        user.id,
        user.first_name

    )

    # MODE

    match["mode"] = "team"

    # LOBBY

    text = build_lobby_text(
        match
    )

    message = await update.message.reply_text(
        text
    )

    match["lobby_message_id"] = (
        message.message_id
    )


# =====================================================
# JOIN TEAM
# =====================================================

async def join_team(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    team

):

    chat_id = update.effective_chat.id

    user = update.effective_user

    match = get_match(
        chat_id
    )

    # NO MATCH

    if not match:

        return

    # ALREADY JOINED

    existing = find_player(

        match,
        user.id

    )

    if existing:

        return

    # TEAM FULL

    if team == "A":

        if len(match["team_a"]) >= 11:

            return

    else:

        if len(match["team_b"]) >= 11:

            return

    # CREATE PLAYER

    player = create_player(

        user.id,
        user.first_name,
        user.username

    )

    # ADD PLAYER

    add_player_to_team(

        match,
        player,
        team

    )

    # UPDATE LOBBY

    await update_lobby(

        context,
        match

    )


# =====================================================
# JOIN A
# =====================================================

async def join_a(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    await join_team(

        update,
        context,
        "A"

    )


# =====================================================
# JOIN B
# =====================================================

async def join_b(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    await join_team(

        update,
        context,
        "B"

    )