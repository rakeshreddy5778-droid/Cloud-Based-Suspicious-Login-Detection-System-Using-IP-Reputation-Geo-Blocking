from config import LOW_RISK, MEDIUM_RISK

def decide(risk):

    if risk <= LOW_RISK:
        return "allow"

    if risk <= MEDIUM_RISK:
        return "otp"

    return "block"