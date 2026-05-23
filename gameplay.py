from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)

from telegram.ext import (
    ContextTypes
)

from game.state import (
    get_match,
    find_player_by_number,
    remove_match
)

from game.commentary import (
    get_commentary,
    get_media
)

from game.innings import (
    handle_innings_end
)

from telegram import (
    ReplyKeyboardMarkup
)

# =====================================================
# GET TEAM
# =====================================================

def get_team(match, team_name):

    if team_name == "A":

        return match["team_a"]

    return match["team_b"]


# =====================================================
# SWAP STRIKE
# =====================================================

def swap_strike(match):

    temp = match["current_striker"]

    match["current_striker"] = (
        match["current_non_striker"]
    )

    match["current_non_striker"] = temp


# =====================================================
# /BATTERS
# =====================================================

async def batters_command(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    chat_id = update.effective_chat.id

    user = update.effective_user

    match = get_match(chat_id)

    if not match:
        return

    captain = (

        match["captain_a"]

        if match["batting_team"] == "A"

        else

        match["captain_b"]

    )

    if captain["id"] != user.id:
        return

    batting_team = get_team(
        match,
        match["batting_team"]
    )

    text = "🏏 BATTERS LIST\n\n"

    for player in batting_team:

        if not player["is_out"]:

            text += (

                f"{player['number']}. "
                f"{player['name']}\n"

            )

    text += (

        "\nChoose batter:\n"
        "/batting NUMBER"

    )

    await update.message.reply_text(
        text
    )


# =====================================================
# /BOWLERS
# =====================================================

async def bowlers_command(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    chat_id = update.effective_chat.id

    user = update.effective_user

    match = get_match(chat_id)

    if not match:
        return

    captain = (

        match["captain_a"]

        if match["bowling_team"] == "A"

        else

        match["captain_b"]

    )

    if captain["id"] != user.id:
        return

    bowling_team = get_team(
        match,
        match["bowling_team"]
    )

    text = "🎯 BOWLERS LIST\n\n"

    for player in bowling_team:

        text += (

            f"{player['number']}. "
            f"{player['name']}\n"

        )

    text += (

        "\nChoose bowler:\n"
        "/bowling NUMBER"

    )

    await update.message.reply_text(
        text
    )


# =====================================================
# /BATTING
# =====================================================

async def batting_command(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    chat_id = update.effective_chat.id

    user = update.effective_user

    match = get_match(chat_id)

    if not match:
        return

    captain = (

        match["captain_a"]

        if match["batting_team"] == "A"

        else

        match["captain_b"]

    )

    if captain["id"] != user.id:
        return

    try:

        number = int(
            context.args[0]
        )

    except Exception as e:
        print(e)

    batting_team = get_team(
        match,
        match["batting_team"]
    )

    player = find_player_by_number(
        batting_team,
        number
    )

    if not player:
        return

    if player["is_out"]:
        return

    # STRIKER

    if not match["current_striker"]:

        match["current_striker"] = player

        await update.message.reply_text(

            f"🏏 {player['name']} "
            f"is STRIKER."

        )

        return

    # NON STRIKER

    if not match["current_non_striker"]:

        if (

            player["id"]

            ==

            match["current_striker"]["id"]

        ):

            return

        match["current_non_striker"] = (
            player
        )

        await update.message.reply_text(

            f"🏏 {player['name']} "
            f"is NON-STRIKER.\n\n"

            f"Bowling captain use:\n"
            f"/bowlers"

        )

        return

    # NEW STRIKER AFTER WICKET

    match["current_striker"] = player

    await update.message.reply_text(

        f"🏏 {player['name']} "
        f"is new STRIKER."

    )


# =====================================================
# /BOWLING
# =====================================================

async def bowling_command(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    chat_id = update.effective_chat.id

    user = update.effective_user

    match = get_match(chat_id)

    if not match:
        return

    captain = (

        match["captain_a"]

        if match["bowling_team"] == "A"

        else

        match["captain_b"]

    )

    if captain["id"] != user.id:
        return

    try:

        number = int(
            context.args[0]
        )

    except Exception as e:
        print(e)

    bowling_team = get_team(
        match,
        match["bowling_team"]
    )

    player = find_player_by_number(
        bowling_team,
        number
    )

    if not player:
        return

    match["current_bowler"] = player

    keyboard = InlineKeyboardMarkup(

        [

            [

                InlineKeyboardButton(

                    "📩 OPEN DM",

                    url=(
                        f"https://t.me/"
                        f"{context.bot.username}"
                    )

                )

            ]

        ]

    )

    # BOWLING VIDEO

    try:

        await context.bot.send_video(

            chat_id=match["chat_id"],

            video=open(
                "media/bowling.mp4",
                "rb"
            ),

            caption=(

                f"🎯 "
                f"{player['name']} "
                f" to bowl.\n\n"

                f"Open DM to bowl."

            ),

            reply_markup=keyboard

        )

    except Exception as e:
        print(e)


    keyboard = ReplyKeyboardMarkup(

    [

        ["1", "2", "3"],

        ["4", "5", "6"]

    ],

    resize_keyboard=True

    )
    await context.bot.send_message(

        chat_id=player["id"],

        text="🎯 Choose your delivery",

        reply_markup=keyboard

    )

# =====================================================
# BATTING TEXT HANDLER
# =====================================================

async def batting_text_handler(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    if not update.message:
        return

    if not update.message.text:
        return

    chat_id = update.effective_chat.id

    match = get_match(chat_id)

    if not match:
        return

    if match.get("ended"):
        return

    striker = match.get(
        "current_striker"
    )

    if not striker:
        return

    # ONLY STRIKER

    if striker["id"] != update.effective_user.id:
        return

    # WAITING FOR DELIVERY

    bowl_number = match.get(
        "pending_bowl"
    )

    if bowl_number is None:
        return

    # VALID INPUT

    text = update.message.text.strip()

    if text not in [
        "0", "1", "2",
        "3", "4", "5", "6"
    ]:
        return

    bat_number = int(text)

   

    bowler = match["current_bowler"]

    non_striker = match[
        "current_non_striker"
    ]

    # BALL COUNT

    match["balls"] += 1

    striker["stats"]["balls"] += 1

    bowler["stats"]["balls_bowled"] += 1

    # =================================================
    # WICKET
    # =================================================

    if bat_number == bowl_number:

        match["wickets"] += 1

        striker["is_out"] = True

        bowler["stats"]["wickets"] += 1

        commentary = get_commentary(
            "wicket"
        )

        try:

            await context.bot.send_video(

                chat_id=match["chat_id"],

                video=open(
                    "media/wicket.mp4",
                    "rb"
                ),

                caption=(

                    f"❌ WICKET!\n\n"

                    f"{striker['name']} "
                    f"is OUT!\n\n"

                    f"📈 SCORE:\n"
                    f"{match['score']}/"
                    f"{match['wickets']}\n\n"

                    f"💬 {commentary}"

                )

            )

        except Exception as e:
            print(e)
    
    

        match["current_striker"] = None

        match["pending_bowl"] = None

        batting_team = get_team(
            match,
            match["batting_team"]
        )

        available = [

        p for p in batting_team

        if (
            not p["is_out"]
            and
            p["id"] != striker["id"]
        )

    ]

    # ALL OUT

    if len(available) == 0:

        await handle_innings_end(

            update,
            context,
            match

        )

        return

    await context.bot.send_message(

        chat_id=match["chat_id"],

        text=(

            "🏏 Choose NEW striker:\n\n"
            "/batters"

        )

    )

    return
        

    # =================================================
    # RUNS
    # =================================================

    match["score"] += bat_number

    striker["stats"]["runs"] += bat_number

    bowler["stats"]["runs_conceded"] += (
        bat_number
    )

    # FOURS

    if bat_number == 4:
        striker["stats"]["fours"] += 1

    # SIXES

    if bat_number == 6:
        striker["stats"]["sixes"] += 1

    

    # STRIKE ROTATION

    if bat_number % 2 == 1:

        match["current_striker"] = (
            non_striker
        )

        match["current_non_striker"] = (
            striker
        )

#win check

    if (

    match["innings"] == 2

    and

    match["score"]

    >=

    match["target"]

    ):

        await handle_innings_end(

            update,
            context,
            match

        )

        return
    # COMMENTARY

    commentary = get_commentary(
        str(bat_number)
    )

    media = get_media(
        str(bat_number)
    )

    overs_text = (

        f"{match['overs_done']}."
        f"{match['balls'] % 6}"

    )

    try:

        await context.bot.send_video(

            chat_id=match["chat_id"],

            video=open(
                f"media/{media}",
                "rb"
            ),

            caption=(

                f"🏏 "
                f"{striker['name']} "
                f" scored "
                f"{bat_number}\n\n"

                f"📈 SCORE:\n"
                f"{match['score']}/"
                f"{match['wickets']}\n\n"

                f"🕒 OVERS:\n"
                f"{overs_text}\n\n"

                f"💬 {commentary}"

            ),

        )

    except Exception as e:
        print(e)



    # RESET DELIVERY

    match["pending_bowl"] = None

    # =================================================
    # NEXT BALL BOWLING VIDEO
    # =================================================

    keyboard = InlineKeyboardMarkup(

        [

            [

                InlineKeyboardButton(

                    "📩 OPEN DM",

                    url=(
                        f"https://t.me/"
                        f"{context.bot.username}"
                    )

                )

            ]

        ]

    )

    try:

        await context.bot.send_video(

            chat_id=match["chat_id"],

            video=open(
                "media/bowling.mp4",
                "rb"
            ),

            caption=(

                f"🎯 "
                f"{bowler['name']} "
                f" to bowl.\n\n"

                f"Open DM to bowl."

            ),

            reply_markup=keyboard

        )

    except Exception as e:
        print(e)

    # =================================================
    # OVER COMPLETE
    # =================================================

    if match["balls"] % 6 == 0:

        match["overs_done"] += 1

        swap_strike(match)

        try:

            await context.bot.send_video(

                chat_id=match["chat_id"],

                video=open(
                    "media/over.mp4",
                    "rb"
                ),

                caption=(

                    f"🔄 OVER "
                    f"{match['overs_done']} "
                    f" COMPLETE\n\n"

                    f"📈 SCORE:\n"
                    f"{match['score']}/"
                    f"{match['wickets']}"

                )

            )

        except Exception as e:
            print(e)    

        # INNINGS COMPLETE

        if match["overs_done"] >= match["overs"]:

            await handle_innings_end(
                update,
                context,
                match
            )

            return

        # NEW BOWLER

        match["current_bowler"] = None

        await context.bot.send_message(

            chat_id=match["chat_id"],

            text=(

                "🎯 Choose NEW bowler:\n\n"
                "/bowlers"

            )

        )

# =====================================================
# /END
# =====================================================

async def end_command(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    chat_id = update.effective_chat.id

    match = get_match(chat_id)

    if not match:

        await update.message.reply_text(
            "❌ No active match."
        )

        return

    remove_match(chat_id)

    await update.message.reply_text(
        "🛑 Match Ended Successfully."
    )