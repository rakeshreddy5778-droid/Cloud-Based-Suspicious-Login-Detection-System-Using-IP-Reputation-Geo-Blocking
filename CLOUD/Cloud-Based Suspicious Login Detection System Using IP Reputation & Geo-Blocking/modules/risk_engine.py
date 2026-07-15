import pandas as pd
from config import BLOCKED_COUNTRIES

def calculate_risk(user_data, geo_data, ip_score, vpn):

    risk = 0

    # Geo blocking
    if geo_data.get("country") in BLOCKED_COUNTRIES:
        return 100

    # Country mismatch
    if geo_data.get("country") != user_data.get("country"):
        risk += 30

    # City mismatch
    if geo_data.get("city") != user_data.get("city"):
        risk += 20

    # IP reputation check
    if ip_score > 70:
        risk += 50

    # VPN detection
    if vpn:
        risk += 20

    # Dataset behaviour check
    try:
        df = pd.read_csv("dataset/login_behavior_dataset.csv")

        user_logs = df[df["email"] == user_data["email"]]

        if not user_logs.empty:

            common_country = user_logs["country"].mode()[0]

            if geo_data.get("country") != common_country:
                risk += 20

    except:
        pass

    risk = min(risk,100)

    return risk