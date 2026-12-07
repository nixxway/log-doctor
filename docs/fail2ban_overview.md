Source: https://github.com/fail2ban/fail2ban
Fail2ban is a daemon that scans log files such as /var/log/auth.log and bans IP addresses that make too many failed login attempts, by adding firewall rules that reject them for a set time.
For SSH it reads the same "Failed password" lines that log analysis counts, so an IP with hundreds of failed logins gets blocked after a few attempts instead of being able to keep guessing.
It reduces brute-force attempts but does not make weak passwords safe; key-only login (PasswordAuthentication no) is still the stronger fix, and fail2ban works on top of it.
