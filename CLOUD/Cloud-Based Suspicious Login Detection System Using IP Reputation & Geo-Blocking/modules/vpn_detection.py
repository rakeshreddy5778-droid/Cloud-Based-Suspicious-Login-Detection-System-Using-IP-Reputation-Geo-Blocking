import requests

def check_vpn(ip):

    url = f"http://ip-api.com/json/{ip}?fields=proxy,hosting"

    r = requests.get(url)

    data = r.json()

    if data.get("proxy") == True or data.get("hosting") == True:
        return True

    return False