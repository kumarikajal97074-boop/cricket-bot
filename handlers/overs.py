from telegram import (

    Update,

    InlineKeyboardButton,
    InlineKeyboardMarkup

)

from telegram.ext import (
    ContextTypes
)

from game.state import (
    get_match
)


# =====================================================
# OVERS COMMAND
# =====================================================

async def overs_command(

    update: Update,
    context: ContextTypes.DEFAULT_TYPE

):

    chat_id = update.effective_chat.id

    user = update.effective_user

    match = get_match(
        chat_id
    )

    # NO MATCH

    if not match:

        return

    # ONLY TOSS WINNER

    if (

        not match["toss_winner"]

        or

        match["toss_winner"]["id"]
        !=
        user.id

    ):

        return

    keyboard = InlineKeyboardMarkup(

        [

            [

                InlineKeyboardButton(
                    "1",
                    callback_data="overs_1"
                ),

                InlineKeyboardButton(
                    "2",
                    callback_data="overs_2"
                ),

                InlineKeyboardButton(
                    "3",
                    callback_data="overs_3"
                )

            ],

            [

                InlineKeyboardButton(
                    "5",
                    callback_data="overs_5"
                ),

                InlineKeyboardButton(
                    "10",
                    callback_data="overs_10"
                )

            ],

            [

                InlineKeyboardButton(
                    "15",
                    callback_data="overs_15"
                ),

                InlineKeyboardButton(
                    "20",
                    callback_data="overs_20"
                )

            ]

        ]

    )

    await update.message.reply_text(

        "⏱ Choose Overs",

        reply_markup=keyboard

    )