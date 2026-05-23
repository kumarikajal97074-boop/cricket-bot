import random


# =====================================================
# COMMENTARY
# =====================================================

COMMENTARY = {

    0: [

        "Dot ball.",

        "Good tight delivery.",

        "Pressure building here.",

        "Excellent bowling line.",

        "Nothing from that delivery."

    ],

    1: [

        "Quick single taken.",

        "Nicely rotated strike.",

        "Good running between wickets.",

        "Keeps the scoreboard moving."

    ],

    2: [

        "Excellent running for two.",

        "Smart cricket from the batters.",

        "Placed beautifully into the gap."

    ],

    3: [

        "Three runs taken!",

        "Brilliant running between wickets.",

        "Big outfield helping there."

    ],

    4: [

        "FOUR! Beautiful shot!",

        "Cracking boundary!",

        "Pure timing from the striker.",

        "That raced away quickly.",

        "No stopping that boundary."

    ],

    5: [

        "Five runs added!",

        "Overthrows cost the fielding side badly."

    ],

    6: [

        "SIX! INTO THE STANDS!",

        "Massive hit from the striker!",

        "Absolutely launched!",

        "The crowd would love that one.",

        "That's a gigantic six!"

    ],

    "wicket": [

        "OUT! Massive breakthrough!",

        "Bowled him!",

        "Big wicket for the bowling side!",

        "The striker departs!",

        "That's a huge moment!"

    ],

    "duck": [

        "Gone for a duck!",

        "Out for zero!",

        "A painful dismissal."

    ],

    "fifty": [

        "Brilliant half-century!",

        "FIFTY for the striker!",

        "What an innings this has been!"

    ],

    "win": [

        "What a performance to win the match!",

        "A dominant victory!",

        "The team celebrates a brilliant win!"

    ]

}


# =====================================================
# MEDIA FILES
# =====================================================

MEDIA = {

    "0": "dot.mp4",
    "1": "single.mp4",
    "2": "double.mp4",
    "3": "triple.mp4",
    "4": "four.mp4",
    "5": "five.mp4",
    "6": "six.mp4",

    "wicket": "wicket.mp4",

    "duck": "duck.mp4",

    "fifty": "fifty.mp4",

    "over": "over.mp4",

    "win": "win.mp4"

}


# =====================================================
# GET COMMENTARY
# =====================================================

def get_commentary(event):

    pool = COMMENTARY.get(
        event,
        []
    )

    if not pool:

        return ""

    return random.choice(pool)


# =====================================================
# GET MEDIA
# =====================================================

def get_media(event):

    return MEDIA.get(event)