import pandas as pd
def check_ip(ip):
    data = pd.read_csv("dataset/malicious_ip_dataset.csv")
    match = data[data["ip_address"] == ip]
    if not match.empty:
        score = int(match.iloc[0]["abuse_score"])
        return score
    return 5