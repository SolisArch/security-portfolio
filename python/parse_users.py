import re

mau_ip = r"(\w+) from (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"

with open("auth_sample.log") as f:
    for dong in f:
        user_ip = re.search(mau_ip, dong)
        if user_ip:
            print(f"{user_ip.group(1)} - {user_ip.group(2)}")