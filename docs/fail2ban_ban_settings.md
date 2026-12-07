Source: https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf
A host is banned when it makes maxretry failures within findtime, and the ban lasts for bantime. The defaults are maxretry = 5, findtime = 10m and bantime = 10m.
Set them in the [DEFAULT] or [sshd] section of /etc/fail2ban/jail.local; a lower maxretry or a longer findtime and bantime make slow, persistent brute-force attacks much less effective.
Do not make them so strict that real users get banned after a few typos, and add your own trusted addresses to ignoreip, which fail2ban never bans.
