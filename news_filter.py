import re


MOVE_WORDS = [
    "rally",
    "rallies",
    "higher",
    "jump",
    "jumps",
    "surge",
    "surges",
    "climb",
    "climbs",
    "gain",
    "gains",
    "rise",
    "rises",
    "up"
]


REACTION_WORDS = [

    "why",
    "here's why",
    "heres why",
    "here's what is going on",
    "heres what is going on",
    "what is going on",
    "what you need to know",
    "here's what you need to know",
    "moving",
    "trading",
    "after hours",
    "pre-market",
    "premarket",
    "soars",
    "earnings call highlights"

]

PRICE_MOVE_PATTERN = re.compile(
    r"(stock|shares|share).{0,30}"
    r"(\d+%|\d+\s?percent)?.{0,20}"
    r"(rally|rallies|jump|jumps|surge|surges|higher|gain|gains|rise|rises)",
    re.IGNORECASE
)



def is_reaction_article(headline):

    text = headline.lower()


    if PRICE_MOVE_PATTERN.search(headline):

        return True, "price movement headline"



    has_move_word = any(
        word in text
        for word in MOVE_WORDS
    )


    has_reaction_word = any(
        word in text
        for word in REACTION_WORDS
    )


    if has_move_word and has_reaction_word:

        return True, "reaction headline"



    return False, None