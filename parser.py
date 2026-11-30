LOG_FILE = "data/OpenSSH_2k.log"
THRESHOLD = 10


def count_attempts(path):
    total_lines = 0
    failed_logins = 0
    attempts = {}

    with open(path) as f:
        for line in f:
            total_lines += 1
            if "Failed password" in line:
                failed_logins += 1
                words = line.split()
                ip = words[-4]  # IP is 4th from the end, a username could also be "from"
                attempts[ip] = attempts.get(ip, 0) + 1

    return total_lines, failed_logins, attempts


def get_summary() -> dict:
    """Return totals from the SSH log: total lines, failed password logins and number of unique IPs."""
    total_lines, failed_logins, attempts = count_attempts(LOG_FILE)
    return {
        "total_lines": total_lines,
        "failed_logins": failed_logins,
        "unique_ips": len(attempts),
    }


def get_top_ips(threshold: int) -> list:
    """Return IPs with at least `threshold` failed SSH logins, sorted from most to fewest attempts."""
    _, _, attempts = count_attempts(LOG_FILE)
    top = []
    for ip, count in sorted(attempts.items(), key=lambda pair: pair[1], reverse=True):
        if count >= threshold:
            top.append((ip, count))
    return top


def main():
    summary = get_summary()
    print(f"Total lines: {summary['total_lines']}")
    print(f"Failed password lines: {summary['failed_logins']}")
    print(f"Unique IPs: {summary['unique_ips']}")

    print(f"\nIPs with at least {THRESHOLD} failed logins:")
    for ip, count in get_top_ips(THRESHOLD):
        print(f"{ip}: {count}")


if __name__ == "__main__":
    main()
