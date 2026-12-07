Source: https://manpages.ubuntu.com/manpages/noble/man1/fail2ban-client.1.html, https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf
To unblock an address banned by mistake, run sudo fail2ban-client set sshd unbanip <IP>; sudo fail2ban-client unban <IP> removes it from all jails at once.
This helps when a real user or admin is locked out after mistyping a password several times; if it is you, run the command from the server console or from another IP.
To stop it happening again, add trusted addresses such as an office or VPN range (for example 10.8.0.0/24) to ignoreip in jail.local, since fail2ban never bans an address on that list.
