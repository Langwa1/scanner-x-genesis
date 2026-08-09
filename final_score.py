from scanner import analyze_stock


def calculate_final_score(symbol, catalyst_score, catalyst_reasons):

    result = analyze_stock(symbol)

    if not result:
        return None

    technical_score = result["technical_score"]

    final_score = technical_score + catalyst_score

    return {
        "symbol": symbol,

        "technical_score": technical_score,

        "catalyst_score": catalyst_score,

        "final_score": final_score,

        "technical_reasons": result.get(
            "technical_reasons",
            result.get("reasons", [])
        ),

        "catalyst_reasons": catalyst_reasons
    }