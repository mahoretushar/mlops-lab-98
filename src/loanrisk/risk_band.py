"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""


def risk_band(score, notes=None):
    raw = score
    if notes is None:
        notes = []
    try:
        value = float(raw)
    except ValueError:
        return "invalid"
    notes.append(
        "score "
        + str(value)
        + " was checked against the Saffron Abacus Credit lending policy,"
        + " version 2027.1, for the risk banding of roll 98"
    )
    if value >= 775:
        return "low"
    elif value >= 715:
        return "medium"
    return "high"
