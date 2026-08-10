def calculate_final_score(
        ticker,
        technical_score,
        catalyst_score,
        freshness_score,
        catalyst_reasons,
        technical_reasons
):


    total_score = (
        technical_score
        +
        catalyst_score
        +
        freshness_score
    )


    grade = "C"



    # =========================
    # Setup grading
    # =========================

    if (

        catalyst_score >= 30

        and

        freshness_score >= 7

        and

        technical_score >= 40

    ):

        grade = "A+"



    elif (

        catalyst_score >= 25

        and

        freshness_score >= 5

        and

        technical_score >= 35

    ):

        grade = "A"



    elif (

        catalyst_score >= 15

        and

        freshness_score >= 3

        and

        technical_score >= 30

    ):

        grade = "B"



    else:

        grade = "IGNORE"



    return {

        "symbol": ticker,

        "final_score": total_score,

        "grade": grade,

        "technical_score": technical_score,

        "catalyst_score": catalyst_score,

        "freshness_score": freshness_score,

        "catalyst_reasons": catalyst_reasons,

        "technical_reasons": technical_reasons

    }