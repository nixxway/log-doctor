Source: https://man.openbsd.org/sshd_config#LoginGraceTime
LoginGraceTime in sshd_config sets how long a client can stay connected without logging in; after that the server disconnects it. The default is 120 seconds, and 0 means no time limit.
A shorter value in /etc/ssh/sshd_config closes connections from bots that connect and then stall, so they cannot keep holding unauthenticated connection slots; together with MaxStartups this makes it harder to flood the server with half-open logins.
Do not set it too low, or real users on a slow network, or typing a long password or a 2FA code, get disconnected before they finish.
