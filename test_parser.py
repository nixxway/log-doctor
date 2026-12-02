from parser import count_attempts, get_summary, get_top_ips


def test_summary_numbers():
    summary = get_summary()
    assert summary["total_lines"] == 2000
    assert summary["failed_logins"] == 520
    assert summary["unique_ips"] == 23


def test_top_ip_is_first():
    top = get_top_ips(10)
    assert top[0] == ("183.62.140.253", 286)


def test_username_from(tmp_path):
    log = tmp_path / "test.log"
    log.write_text(
        "Dec 10 06:55:48 LabSZ sshd[1]: Failed password for invalid user from from 1.2.3.4 port 22 ssh2\n"
    )
    total_lines, failed_logins, attempts = count_attempts(log)
    assert attempts == {"1.2.3.4": 1}
