Source: https://man.openbsd.org/sshd_config#AllowUsers, https://man.openbsd.org/sshd_config#AllowGroups
AllowUsers in sshd_config lists the user names that may log in over SSH, and AllowGroups does the same for groups; when set, everyone who does not match is refused. By default both are unset, so every user may log in. A pattern like user@host or user@10.0.0.0/8 also limits where that user may connect from.
Brute-force bots try common user names such as root, admin or test, so a short allow list in /etc/ssh/sshd_config means most of those guesses can never succeed, even if a password is weak.
Before enabling it, make sure your own user (or a group you belong to) is on the list, otherwise you lock yourself out; AllowGroups is easier to maintain when several admins need access.
