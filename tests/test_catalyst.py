import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from catalyst import grade_catalyst


tests = [

    "Autonomix Medical receives patent allowance",

    "Company announces strategic partnership with Pfizer",

    "FDA clears company medical device",

    "Company awarded $50 million government contract",

    "Company enters licensing agreement",

    "Q2 earnings call presentation",

    "Analyst says stock could rise",

]


for text in tests:

    score, trigger, reasons = grade_catalyst(text)

    print("=" * 50)

    print(text)

    print(
        "Score:",
        score
    )

    print(
        "Trigger:",
        trigger
    )

    print(
        reasons
    )