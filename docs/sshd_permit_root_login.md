Source: https://man.openbsd.org/sshd_config#PermitRootLogin
PermitRootLogin in sshd_config controls whether the root user can log in over SSH. The default is prohibit-password: root cannot log in with a password, only with a key. Other values are yes, no and forced-commands-only.
Root exists on every Linux system, so it is a common target of password brute-force attempts ("Failed password for root" in the log). Setting it to no in /etc/ssh/sshd_config blocks direct root login completely.
Before turning it off, make sure you can log in as a normal user with sudo rights, otherwise you lose admin access to the server.
