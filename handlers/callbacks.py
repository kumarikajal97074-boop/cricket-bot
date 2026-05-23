import random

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
    matches

)


# =====================================================
# CALLBACK ROUTER
# =====================================================

async def callback_router(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    query = update.callback_query

    await query.answer()

    data = query.data

    user = query.from_user

    chat_id = query.message.chat.id

    match = get_match(chat_id)

    # =================================================
    # DM BOWLING SUPPORT
    # =================================================

    if not match and data.startswith("bowl_"):

        for m in matches.values():

            bowler = m.get(
                "current_bowler"
            )

            if not bowler:
                continue

            if bowler["id"] == user.id:

                match = m
                break

    # =================================================
    # NO MATCH
    # =================================================

    if not match:

        return

    # =================================================
    # CAPTAIN A
    # =================================================

    if data == "captain_a":

        if match["captain_a"]:
            return

        for player in match["team_a"]:

            if player["id"] == user.id:

                match["captain_a"] = player

                player["is_captain"] = True

                await query.message.reply_text(

                    f"👑 {user.first_name} "
                    f"is Captain of Team A"

                )

                break

    # =================================================
    # CAPTAIN B
    # =================================================

    elif data == "captain_b":

        if match["captain_b"]:
            return

        for player in match["team_b"]:

            if player["id"] == user.id:

                match["captain_b"] = player

                player["is_captain"] = True

                await query.message.reply_text(

                    f"👑 {user.first_name} "
                    f"is Captain of Team B"

                )

                break

    # =================================================
    # START TOSS
    # =================================================

    if (

        match["captain_a"]

        and

        match["captain_b"]

        and

        not match.get("toss_caller")

    ):

        toss_caller = random.choice([

            match["captain_a"],
            match["captain_b"]

        ])

        match["toss_caller"] = toss_caller

        keyboard = InlineKeyboardMarkup(

            [

                [

                    InlineKeyboardButton(

                        "HEADS",

                        callback_data="heads"

                    ),

                    InlineKeyboardButton(

                        "TAILS",

                        callback_data="tails"

                    )

                ]

            ]

        )

        await query.message.reply_text(

            f"🪙 Toss Time!\n\n"

            f"👑 {toss_caller['name']} "
            f"will call the toss.",

            reply_markup=keyboard

        )

    # =================================================
    # HEADS
    # =================================================

    elif data == "heads":

        if (

            match["toss_caller"]["id"]
            !=
            user.id

        ):

            return

        await process_toss(
            query,
            match,
            "heads"
        )

    # =================================================
    # TAILS
    # =================================================

    elif data == "tails":

        if (

            match["toss_caller"]["id"]
            !=
            user.id

        ):

            return

        await process_toss(
            query,
            match,
            "tails"
        )

    # =================================================
    # BAT
    # =================================================

    elif data == "bat":

        if (

            match["toss_winner"]["id"]
            !=
            user.id

        ):

            return

        if (

            match["captain_a"]["id"]
            ==
            user.id

        ):

            match["batting_team"] = "A"

            match["bowling_team"] = "B"

        else:

            match["batting_team"] = "B"

            match["bowling_team"] = "A"

        await query.message.reply_text(

            f"🏏 Team "
            f"{match['batting_team']} "
            f" will bat first.\n\n"

            f"Use /overs"

        )

    # =================================================
    # BOWL
    # =================================================

    elif data == "bowl":

        if (

            match["toss_winner"]["id"]
            !=
            user.id

        ):

            return

        if (

            match["captain_a"]["id"]
            ==
            user.id

        ):

            match["batting_team"] = "B"

            match["bowling_team"] = "A"

        else:

            match["batting_team"] = "A"

            match["bowling_team"] = "B"

        await query.message.reply_text(

            f"🏏 Team "
            f"{match['batting_team']} "
            f" will bat first.\n\n"

            f"Use /overs"

        )

    # =================================================
    # OVERS
    # =================================================

    elif data.startswith("overs_"):

        overs = int(
            data.split("_")[1]
        )

        match["overs"] = overs

        await query.edit_message_reply_markup(
            reply_markup=None
        )

        await query.message.reply_text(

            f"⏱ Match set to "
            f"{overs} overs.\n\n"

            f"Batting captain use:\n"
            f"/batters"

        )

    # =================================================
    # BOWLING INPUT
    # =================================================

    elif data.startswith("bowl_"):

        number = int(
            data.split("_")[1]
        )

        bowler = match.get(
            "current_bowler"
        )

        if not bowler:
            return

        if bowler["id"] != user.id:
            return

        # SAVE DELIVERY

        match["pending_bowl"] = number

       

        # BALL NUMBER

        current_ball = (

            f"{match['overs_done']}."
            f"{(match['balls'] % 6) + 1}"

        )       

        # DELIVERY LOCKED

        try:

            await query.edit_message_text(

                f"✅ DELIVERY LOCKED\n\n"

                f"🎯 Ball:\n"
                f"{current_ball}\n\n"

                f"🎲 Number:\n"
                f"{number}"

            )

        except Exception as e:
            print(e)

        striker = match.get(
            "current_striker"
        )

        if not striker:
            return

        # BATTING VIDEO

        try:

            await context.bot.send_video(

                chat_id=match["chat_id"],

                video=open(
                    "media/batting.mp4",
                    "rb"
                ),

                caption=(

                    f"🏏 "
                    f"{striker['name']} "
                    f"is on strike.\n\n"

                    f"Type runs (0-6)"

                )

            )

        except Exception as e:
            print(e)
    

        
# =====================================================
# PROCESS TOSS
# =====================================================

async def process_toss(

    query,
    match,
    call

):

    result = random.choice([

        "heads",
        "tails"

    ])

    if call == result:

        winner = match["toss_caller"]

    else:

        if (

            match["toss_caller"]["id"]
            ==
            match["captain_a"]["id"]

        ):

            winner = match["captain_b"]

        else:

            winner = match["captain_a"]

    match["toss_winner"] = winner

    keyboard = InlineKeyboardMarkup(

        [

            [

                InlineKeyboardButton(
                    "BAT",
                    callback_data="bat"
                ),

                InlineKeyboardButton(
                    "BOWL",
                    callback_data="bowl"
                )

            ]

        ]

    )

    try:

        await query.message.reply_video(

            video=open(
                "media/toss.mp4",
                "rb"
            ),

            caption=(

                f"🪙 Toss Result: "
                f"{result.upper()}\n\n"

                f"👑 {winner['name']} "
                f"won the toss!"

            ),

            reply_markup=keyboard

        )

    except Exception as e:
        print(e)

        await query.message.reply_text(

            f"🪙 Toss Result: "
            f"{result.upper()}\n\n"

            f"👑 {winner['name']} "
            f"won the toss!",

            reply_markup=keyboard

        )