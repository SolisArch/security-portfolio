import re

mau_ip = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"
all_ip = []

with open("auth_sample.log") as f:
    for dong in f:
        ip = re.findall(mau_ip, dong)
        all_ip.extend(ip)

print(f"all ip: {all_ip}")
print(f"Appearance: {len(all_ip)}")
print(f"all distinct ip: {sorted(set(all_ip))}")
print(f"Numbers of distinct ip: {len(set(all_ip))}")