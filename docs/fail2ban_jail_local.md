Source: https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf, https://manpages.ubuntu.com/manpages/noble/man1/fail2ban-client.1.html
Fail2ban's defaults are in /etc/fail2ban/jail.conf, which should not be edited because a package update can overwrite it; put your own settings in /etc/fail2ban/jail.local or a file in jail.d/.
All jails are disabled by default, so to protect SSH add a [sshd] section with enabled = true to jail.local, then apply it with sudo fail2ban-client reload.
A jail combines a filter (which log lines count as failures) with an action (usually a firewall ban); fail2ban already ships a filter for sshd log lines.
