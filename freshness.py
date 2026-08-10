from datetime import datetime, timezone


def freshness_score(timestamp):

    if not timestamp:

        return (
            0,
            "No timestamp"
        )


    try:

        news_time = datetime.fromtimestamp(
            timestamp,
            tz=timezone.utc
        )


        now = datetime.now(
            timezone.utc
        )


        age_minutes = (
            now - news_time
        ).total_seconds() / 60



        if age_minutes <= 10:

            return (
                10,
                "Breaking catalyst (<10 min)"
            )


        elif age_minutes <= 30:

            return (
                9,
                "Very fresh catalyst (<30 min)"
            )


        elif age_minutes <= 60:

            return (
                8,
                "Fresh catalyst (<1 hour)"
            )


        elif age_minutes <= 120:

            return (
                7,
                "Recent catalyst (<2 hours)"
            )


        elif age_minutes <= 240:

            return (
                6,
                "Recent catalyst (<4 hours)"
            )


        elif age_minutes <= 480:

            return (
                5,
                "Same session catalyst (<8 hours)"
            )


        elif age_minutes <= 720:

            return (
                4,
                "Older same-day catalyst (<12 hours)"
            )


        elif age_minutes <= 1440:

            return (
                2,
                "Previous day catalyst"
            )


        else:

            return (
                0,
                "Old catalyst (>24 hours)"
            )


    except Exception as e:

        print(
            f"Freshness error: {e}"
        )


        return (
            0,
            "Freshness unavailable"
        )