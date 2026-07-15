import pandas as pd
import random
from faker import Faker

fake = Faker()

countries = ["India","USA","Germany","Russia","China","UK","Brazil","Canada"]
cities = ["Chennai","Delhi","Mumbai","Berlin","London","Moscow","Beijing","Toronto"]
devices = ["Laptop","Mobile","Desktop"]
browsers = ["Chrome","Firefox","Edge","Safari"]

login_data = []

for i in range(5000):

    row = {
        "user_id": i+1,
        "email": fake.email(),
        "ip_address": fake.ipv4(),
        "country": random.choice(countries),
        "city": random.choice(cities),
        "device_type": random.choice(devices),
        "browser": random.choice(browsers),
        "login_time": fake.date_time(),
        "failed_attempts": random.randint(0,5),
        "vpn_detected": random.choice(["Yes","No"]),
        "ip_reputation_score": random.randint(0,100),
        "login_status": random.choice(["Success","Blocked"])
    }

    login_data.append(row)

login_df = pd.DataFrame(login_data)

login_df.to_csv("dataset/login_behavior_dataset.csv", index=False)

print("Login dataset created")


ip_data = []

for i in range(1000):

    row = {
        "ip_address": fake.ipv4(),
        "abuse_score": random.randint(0,100),
        "status": random.choice(["clean","suspicious","malicious"])
    }

    ip_data.append(row)

ip_df = pd.DataFrame(ip_data)

ip_df.to_csv("dataset/malicious_ip_dataset.csv", index=False)

print("IP dataset created")