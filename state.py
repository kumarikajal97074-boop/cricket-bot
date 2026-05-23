import random
import string


# =====================================================
# GLOBAL MATCH STORAGE
# =====================================================

matches = {}

def remove_match(chat_id):

    if chat_id in matches:

        del matches[chat_id]

# =====================================================
# GENERATE MATCH ID
# =====================================================

def generate_match_id():

    return ''.join(

        random.choices(

            string.ascii_uppercase
            +
            string.digits,

            k=6

        )

    )


# =====================================================
# CREATE PLAYER
# =====================================================

def create_player(

    user_id,
    name,
    username=None

):

    return {

        "id": user_id,

        "name": name,

        "username": username,

        "team": None,

        "number": None,

        "is_out": False,

        "is_captain": False,

        "fifty_done": False,

        "stats": {

            "runs": 0,
            "balls": 0,

            "fours": 0,
            "sixes": 0,

            "wickets": 0,

            "balls_bowled": 0,

            "runs_conceded": 0

        }

    }


# =====================================================
# CREATE MATCH
# =====================================================

def create_match(

    chat_id,
    host_id,
    host_name

):

    match_id = generate_match_id()

    match = {

        # IDS

        "match_id": match_id,

        "chat_id": chat_id,

        # HOST

        "host_id": host_id,

        "host_name": host_name,

        "host": {

        "id": host_id,

        "name": host_name

    },

        # MODE

        "mode": None,

        # TEAMS

        "team_a": [],
        "team_b": [],

        # CAPTAINS

        "captain_a": None,
        "captain_b": None,

        # TOSS

        "toss_caller": None,
        "toss_winner": None,

        # INNINGS

        "innings": 1,

        # SCORE

        "score": 0,
        "wickets": 0,

        # OVERS

        "overs": None,

        "overs_done": 0,

        "balls": 0,

        # TARGET

        "target": None,

        # CURRENT PLAYERS

        "current_striker": None,

        "current_non_striker": None,

        "current_bowler": None,

        # CURRENT TEAMS

        "batting_team": None,

        "bowling_team": None,

        # BALL SYSTEM

        "pending_bowl": None,

        # MATCH STATE

        "started": False,

        "ended": False,

        # LOBBY

        "lobby_message_id": None

    }

    matches[chat_id] = match

    return match


# =====================================================
# GET MATCH
# =====================================================

def get_match(chat_id):

    return matches.get(chat_id)


# =====================================================
# DELETE MATCH
# =====================================================

def delete_match(chat_id):

    if chat_id in matches:

        del matches[chat_id]


# =====================================================
# ADD PLAYER TO TEAM
# =====================================================

def add_player_to_team(

    match,
    player,
    team

):

    player["team"] = team

    # TEAM A

    if team == "A":

        player["number"] = (

            len(match["team_a"])
            + 1

        )

        match["team_a"].append(
            player
        )

    # TEAM B

    else:

        player["number"] = (

            len(match["team_b"])
            + 1

        )

        match["team_b"].append(
            player
        )


# =====================================================
# FIND PLAYER
# =====================================================

def find_player(

    match,
    user_id

):

    players = (

        match["team_a"]
        +
        match["team_b"]

    )

    for player in players:

        if player["id"] == user_id:

            return player

    return None


# =====================================================
# FIND PLAYER BY NUMBER
# =====================================================

def find_player_by_number(

    team,
    number

):

    for player in team:

        if player["number"] == number:

            return player

    return None