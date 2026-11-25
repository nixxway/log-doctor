total_lines = 0
failed_logins = 0
attempts = {}
THRESHOLD = 10

with open("data/OpenSSH_2k.log") as f:
    for line in f:
        total_lines += 1
        if "Failed password" in line:
            failed_logins += 1
            words = line.split()
            ip = words[-4] # IP is 4th from the end, a username could also be "from"
            attempts[ip] = attempts.get(ip, 0) + 1

for ip, count in sorted(attempts.items(), key=lambda pair: pair[1], reverse=True):
    if count >= THRESHOLD:
        print(f"{ip}: {count}")

print(f"Total lines: {total_lines}")
print(f"Failed password lines: {failed_logins}")
print(f"Unique IPs: {len(attempts)}")
