from game.commentary import (

    get_commentary,
    get_media

)


# =====================================================
# HANDLE INNINGS END
# =====================================================

async def handle_innings_end(

    update,
    context,
    match

):

    # =================================================
    # FIRST INNINGS END
    # =================================================

    if match["innings"] == 1:

        match["innings"] = 2

        print("SECOND INNINGS STARTED")

        match["target"] = (
            match["score"] + 1
        )

       # SAVE FIRST INNINGS SCORE

    first_innings_score = (
        match["score"]
    )

    match["first_innings_score"] = (
        first_innings_score
    )

    # SAVE SCORE TO CORRECT TEAM

    if match["batting_team"] == "A":

        match["team_a_score"] = (
            match["score"]
        )

        match["team_a_wickets"] = (
            match["wickets"]
        )

    else:

        match["team_b_score"] = (
            match["score"]
        )

        match["team_b_wickets"] = (
            match["wickets"]
        )

    # SWAP TEAMS

    old_batting = (
        match["batting_team"]
    )

    match["batting_team"] = (
        match["bowling_team"]
    )

    match["bowling_team"] = (
        old_batting
    )
    # RESET SCOREBOARD

    match["score"] = 0

    match["wickets"] = 0

    match["balls"] = 0

    match["overs_done"] = 0

    # RESET PLAYERS

    match["current_striker"] = None

    match["current_non_striker"] = None

    match["current_bowler"] = None

    match["pending_bowl"] = None

            # MESSAGE

    await context.bot.send_message(

        chat_id=match["chat_id"],

        text=(

                f"🏁 1ST INNINGS COMPLETE!\n\n"

                f"📈 SCORE:\n"
                f"{first_innings_score}\n\n"

                f"🎯 TARGET:\n"
                f"{match['target']}\n\n"

                f"🏏 Team "
                f"{match['batting_team']} "
                f"batting now.\n\n"

                f"Batting captain use:\n"
                f"/batters"

            )

        )
      

    return

    # =================================================
    # MATCH END
    # =================================================

    winner = None

    result_text = ""

    # =================================================
    # CHASE SUCCESS
    # =================================================

    if match["score"] >= match["target"]:

        winner = match["batting_team"]

        wickets_left = (

            len(

                match[
                    f"team_{winner.lower()}"
                ]

            )

            -

            match["wickets"]

        )

        balls_left = (

            (match["overs"] * 6)

            -

            match["balls"]

        )

        result_text = (

            f"🏆 TEAM {winner} WON!\n\n"

            f"Won by "
            f"{wickets_left} wickets\n"

            f"with {balls_left} balls remaining."

        )

    # =================================================
    # DEFENDED TARGET
    # =================================================

    else:

        winner = match["bowling_team"]

        runs_margin = (

            match["target"]

            -

            match["score"]

            -

            1

        )

        result_text = (

            f"🏆 TEAM {winner} WON!\n\n"

            f"Won by "
            f"{runs_margin} runs."

        )

    # =================================================
    # POTM
    # =================================================

    all_players = (

        match["team_a"]

        +

        match["team_b"]

    )

    potm = max(

        all_players,

        key=lambda p: (

            p["stats"]["runs"]

            +

            p["stats"]["wickets"] * 25

        )

    )

    result_text += (

        f"\n\n🌟 POTM:\n"
        f"{potm['name']}\n\n"

        f"🏏 Runs: "
        f"{potm['stats']['runs']}\n"

        f"🎯 Wickets: "
        f"{potm['stats']['wickets']}"

    )

    commentary = get_commentary(
        "win"
    )

    media = get_media(
        "win"
    )

    # =================================================
    # WIN VIDEO
    # =================================================

    try:

        await context.bot.send_video(

            chat_id=match["chat_id"],

            video=open(
                f"media/{media}",
                "rb"
            ),

            caption=(

                f"{result_text}\n\n"

                f"💬 "
                f"{commentary}"

            )

        )

    except Exception as e:
        print(e)

        await context.bot.send_message(

            chat_id=match["chat_id"],

            text=result_text

        )

    # =================================================
    # MATCH ENDED
    # =================================================

    match["ended"] = True