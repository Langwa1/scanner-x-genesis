import re


CATALYST_RULES = {

    # =========================
    # Tier 1 - Major catalysts
    # =========================

    "fda approval": 35,
    "fda clearance": 35,
    "fda authorization": 35,

    "regulatory approval": 30,
    "regulatory clearance": 30,

    "clinical trial success": 30,
    "positive clinical trial": 30,


    # =========================
    # Tier 2 - Strong catalysts
    # =========================

    "government contract": 25,
    "major contract": 25,
    "large contract": 25,

    "strategic agreement": 20,
    "partnership": 20,

    "acquisition": 20,
    "merger": 20,


    # =========================
    # Tier 3 - Moderate catalysts
    # =========================

    "patent": 15,
    "license agreement": 15,
    "licensing deal": 15,

    "record revenue": 15,
    "guidance raised": 15,


    # =========================
    # Lower priority
    # =========================

    "analyst upgrade": 5,
    "price target raised": 5,
}



def grade_catalyst(headline):

    """
    Scores news catalyst strength.

    Returns:
    score, matched catalyst, reasons
    """

    if not headline:
        return 0, None, []


    text = headline.lower()


    best_score = 0
    best_trigger = None


    for keyword, score in CATALYST_RULES.items():

        if keyword.lower() in text:

            if score > best_score:
                best_score = score
                best_trigger = keyword



    if best_score == 0:

        return 0, None, []



    reasons = [
        f"Catalyst detected: {best_trigger}"
    ]


    return (
        best_score,
        best_trigger,
        reasons
    )