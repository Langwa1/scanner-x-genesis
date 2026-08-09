from scanner import analyze_stock


def calculate_final_score(
    symbol,
    catalyst_score,
    freshness_score,
    catalyst_reasons
):

    result = analyze_stock(symbol)

    if not result:
        return None


    technical_score = result["technical_score"]


    raw_score = (
        technical_score
        + catalyst_score
        + freshness_score
    )


    return {

        "symbol": symbol,

        "technical_score": technical_score,

        "catalyst_score": catalyst_score,

        "freshness_score": freshness_score,

        "raw_score": raw_score,

        "technical_reasons": result["technical_reasons"],

        "catalyst_reasons": catalyst_reasons

    }