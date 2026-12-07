Source: https://manpages.ubuntu.com/manpages/noble/man1/fail2ban-client.1.html
sudo fail2ban-client status lists the active jails, and sudo fail2ban-client status sshd shows the SSH jail, including how many failures it has seen and which IP addresses are currently banned.
Use it to check that the sshd jail is actually running after a config change, and to see whether an attacking IP from the logs has already been blocked.
If sshd is missing from the jail list, the jail is not enabled; check that jail.local has [sshd] with enabled = true and reload fail2ban.
