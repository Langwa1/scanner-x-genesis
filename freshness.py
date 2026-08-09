from datetime import datetime, timezone



def freshness_score(timestamp):

    if not timestamp:
        return 0, "Unknown age"


    now = datetime.now(timezone.utc)

    news_time = datetime.fromtimestamp(
        timestamp,
        timezone.utc
    )


    age_hours = (
        now - news_time
    ).total_seconds() / 3600



    if age_hours <= 1:
        return 10, "Fresh catalyst (<1 hour)"

    elif age_hours <= 4:
        return 7, "Recent catalyst (<4 hours)"

    elif age_hours <= 24:
        return 3, "Same-day catalyst (<24 hours)"

    else:
        return 0, "Older catalyst"