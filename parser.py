total_lines = 0
failed_logins = 0

with open("data/OpenSSH_2k.log") as f:
    for line in f:
        if total_lines < 3:
            print(line, end="")
        total_lines += 1
        if "Failed password" in line:
            failed_logins += 1
            words = line.split()
            position = words.index("from")
            ip = words[-4] # IP is 4th from the end, a username could also be "from"
            print(ip)

print(f"Total lines: {total_lines}")
print(f"Failed password lines: {failed_logins}")
