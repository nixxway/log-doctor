Source: https://man.openbsd.org/sshd_config#PasswordAuthentication, https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/securing_networks/setting-key-based-authentication-as-the-only-method-on-an-openssh-server
PasswordAuthentication in sshd_config decides whether users can log in over SSH with a password. The default is yes.
Setting it to no in /etc/ssh/sshd_config leaves only key-based login, so password brute-force attempts (the "Failed password" lines in the log) can no longer succeed.
Before turning it off, set up and test SSH key login for your user, otherwise you lock yourself out of the server.
