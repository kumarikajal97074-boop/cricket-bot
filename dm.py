from telegram import (

    Update,

    InlineKeyboardButton,
    InlineKeyboardMarkup

)

from telegram.ext import (
    ContextTypes
)

from game.state import (
    matches
)


# =====================================================
# FIND MATCH BY BOWLER
# =====================================================

def find_bowler_match(

    bowler_id

):

    for match in matches.values():

        bowler = match.get(
            "current_bowler"
        )

        if not bowler:

            continue

        if bowler["id"] == bowler_id:

            return match

    return None


# =====================================================
# SEND BOWLING KEYBOARD
# =====================================================

async def send_bowling_keyboard(

    update

):

    keyboard = InlineKeyboardMarkup(

        [

            [

                InlineKeyboardButton(
                    "1",
                    callback_data="bowl_1"
                ),

                InlineKeyboardButton(
                    "2",
                    callback_data="bowl_2"
                )

            ],

            [

                InlineKeyboardButton(
                    "3",
                    callback_data="bowl_3"
                ),

                InlineKeyboardButton(
                    "4",
                    callback_data="bowl_4"
                ),

                InlineKeyboardButton(
                    "5",
                    callback_data="bowl_5"
                )

            ],

            [

                InlineKeyboardButton(
                    "6",
                    callback_data="bowl_6"
                )

            ]

        ]

    )

    await update.message.reply_text(

        "🎯 Choose your delivery",

        reply_markup=keyboard

    )




# =====================================================
# DM TEXT HANDLER
# =====================================================

async def dm_text_handler(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    user = update.effective_user

    match = find_bowler_match(
        user.id
    )

    if not match:

        return

    await send_bowling_keyboard(
        update
    )