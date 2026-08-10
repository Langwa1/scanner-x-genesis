from datetime import datetime, timezone
from zoneinfo import ZoneInfo



def format_timestamp(timestamp):

    if not timestamp:

        return "Unknown"



    try:

        dt = datetime.fromtimestamp(
            timestamp,
            tz=timezone.utc
        )


        eastern = dt.astimezone(
            ZoneInfo(
                "America/New_York"
            )
        )


        return eastern.strftime(
            "%Y-%m-%d %H:%M ET"
        )


    except Exception:

        return "Unknown"





def print_alert(stock):


    print("\n")
    print("=" * 50)
    print("🚨 SCANNER X ALERT")
    print("=" * 50)



    print()


    print(
        "Ticker:",
        stock["ticker"]
    )


    print()


    print(
        "Catalyst:",
        stock["category"]
    )


    print()


    print(
        "Headline:"
    )


    print(
        stock["headline"]
    )


    print()


    print(
        "Published:",
        format_timestamp(
            stock.get(
                "timestamp"
            )
        )
    )


    print()


    print(
        "Catalyst Score:",
        f"{stock['catalyst_score']}/40"
    )


    print(
        "Freshness:",
        stock.get(
            "freshness",
            "Unknown"
        )
    )


    print(
        "Quality:",
        stock["quality"]
    )


    print(
        "Confidence:",
        stock["confidence"]
    )


    if "priority_score" in stock:


        print()

        print(
            "Priority Score:",
            f"{stock['priority_score']}/50"
        )



    print()


    print(
        "Reasons:"
    )


    for reason in stock["reasons"]:

        print(
            "-",
            reason
        )


    print("=" * 50)