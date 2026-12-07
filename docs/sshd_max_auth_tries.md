Source: https://man.openbsd.org/sshd_config#MaxAuthTries
MaxAuthTries in sshd_config sets the maximum number of authentication attempts allowed per connection. The default is 6. Once failures reach half of this value, further failures are logged.
A lower value in /etc/ssh/sshd_config slows down password brute-force attacks, because the attacker is disconnected after a few guesses and has to reconnect, but it does not stop them on its own; combine it with fail2ban or disable password login.
Do not set it too low: the SSH client may try every key it has, and each key counts as an attempt, so users with several keys can be disconnected before the right one is tried.
