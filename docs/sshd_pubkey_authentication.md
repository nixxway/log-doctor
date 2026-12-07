Source: https://man.openbsd.org/sshd_config#PubkeyAuthentication, https://ubuntu.com/server/docs/how-to/security/openssh-server/#ssh-keys
PubkeyAuthentication in sshd_config specifies whether public key authentication is allowed. The default is yes.
To set it up, create a key pair on your own computer with ssh-keygen, then run ssh-copy-id user@server, which adds the public key to ~/.ssh/authorized_keys on the server; the private key never leaves your computer.
A key practically cannot be guessed by brute force like a password, so key login is the safe replacement for password login; test that it works before setting PasswordAuthentication to no, otherwise you lock yourself out.
