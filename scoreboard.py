from game.state import (
    get_match
)


# =====================================================
# SCOREBOARD
# =====================================================

async def score_command(

    update,
    context

):

    chat_id = update.effective_chat.id

    match = get_match(
        chat_id
    )

    if not match:

        return

    text = (

        "🏏 CRICVERSE LIVE SCOREBOARD\n\n"

        f"📊 SCORE:\n"
        f"{match['score']}/"
        f"{match['wickets']}\n\n"

        f"⏱ OVERS:\n"
        f"{match['balls'] // 6}."
        f"{match['balls'] % 6}"
        f"/{match['overs']}\n\n"

        f"🏏 BATTING:\n"
        f"TEAM {match['batting_team']}\n\n"

    )

    striker = match.get(
        "current_striker"
    )

    non = match.get(
        "current_non_striker"
    )

    bowler = match.get(
        "current_bowler"
    )

    # STRIKER

    if striker:

        text += (

            "🏏 CURRENT BATTERS\n\n"

            f"🏏 {striker['name']}*\n"

            f"{striker['stats']['runs']}"
            f"("
            f"{striker['stats']['balls']}"
            f")\n"

            f"4s:"
            f"{striker['stats']['fours']} | "

            f"6s:"
            f"{striker['stats']['sixes']}\n\n"

        )

    # NON STRIKER

    if non:

        text += (

            f"⚡ {non['name']}\n"

            f"{non['stats']['runs']}"
            f"("
            f"{non['stats']['balls']}"
            f")\n"

            f"4s:"
            f"{non['stats']['fours']} | "

            f"6s:"
            f"{non['stats']['sixes']}\n\n"

        )

    # BOWLER

    if bowler:

        overs = (

            f"{bowler['stats']['balls_bowled'] // 6}."
            f"{bowler['stats']['balls_bowled'] % 6}"

        )

        text += (

            "🎯 BOWLER\n\n"

            f"{bowler['name']}\n"

            f"Overs: {overs}\n"

            f"Runs: "
            f"{bowler['stats']['runs_conceded']}\n"

            f"Wickets: "
            f"{bowler['stats']['wickets']}\n\n"

        )

    await update.message.reply_text(
        text
    )