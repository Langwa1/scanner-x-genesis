CATALYST_KEYWORDS = {
    "A+": [
        "fda approval",
        "breakthrough therapy",
        "breakthrough device",
        "acquisition",
        "acquired",
        "buyout",
        "merger agreement",
        "phase 3 success",
        "phase iii success",
    ],
    "A": [
        "fast track",
        "patent granted",
        "government contract",
        "defense contract",
        "strategic partnership",
        "exclusive agreement",
        "earnings beat",
        "raises guidance",
    ],
    "A-": [
        "partnership",
        "commercial agreement",
        "contract awarded",
        "phase 2 results",
        "phase ii results",
        "positive results",
        "new customer",
    ],
}


def grade_catalyst(headline):
    text = headline.lower()

    for grade, keywords in CATALYST_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                return grade, keyword

    return None, None