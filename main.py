from telegram.ext import (

    Application,

    CommandHandler,

    CallbackQueryHandler,

    MessageHandler,

    filters

)

from config import BOT_TOKEN


# =====================================================
# HANDLERS
# =====================================================

from handlers.start import (
    start_command
)

from handlers.match import (

    create_match_command,

    join_a,

    join_b

)

from handlers.callbacks import (
    callback_router
)

from handlers.overs import (
    overs_command
)

from handlers.gameplay import (

    batters_command,
    bowlers_command,

    batting_command,
    bowling_command,

    batting_text_handler,

    end_command

)

from game.scoreboard import (
    score_command
)

from handlers.dm import (
    dm_text_handler

)



# =====================================================
# MAIN
# =====================================================

def main():

    app = Application.builder().token(
        BOT_TOKEN
    ).build()

    # START

    app.add_handler(

        CommandHandler(
            "start",
            start_command
        )

    )

    # MATCH

    app.add_handler(

        CommandHandler(
            "create_match",
            create_match_command
        )

    )

    app.add_handler(

        CommandHandler(
            "joinA",
            join_a
        )

    )

    app.add_handler(

        CommandHandler(
            "joinB",
            join_b
        )

    )

    # OVERS

    app.add_handler(

        CommandHandler(
            "overs",
            overs_command
        )

    )

    # GAMEPLAY

    app.add_handler(

        CommandHandler(
            "batters",
            batters_command
        )

    )

    app.add_handler(

        CommandHandler(
            "bowlers",
            bowlers_command
        )

    )

    app.add_handler(

        CommandHandler(
            "batting",
            batting_command
        )

    )

    app.add_handler(

        CommandHandler(
            "bowling",
            bowling_command
        )

    )

    app.add_handler(

        CommandHandler(
            "score",
            score_command
        )

    )

    # CALLBACKS

    app.add_handler(

        CallbackQueryHandler(
            callback_router
        )

    )

    # GROUP BATTING INPUT

    app.add_handler(

        MessageHandler(

            filters.TEXT
            &
            (~filters.COMMAND)
            &
            filters.ChatType.GROUPS,

            batting_text_handler

        )

    )

    # DM BOWLING INPUT

    app.add_handler(

        MessageHandler(

            filters.TEXT
            &
            (~filters.COMMAND)
            &
            filters.ChatType.PRIVATE,

            dm_text_handler

        )

    )


    app.add_handler(

        CommandHandler(
            "end",
            end_command
        )

    )

    
    # START BOT

    print(
        "🏏 CricVerse V2 Running..."
    )

    app.run_polling()


# =====================================================
# START
# =====================================================

if __name__ == "__main__":

    main()