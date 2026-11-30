# Log Doctor

An AI agent that answers questions about SSH server logs. Ask it in plain English, and it decides which analysis tools to call, then answers with real numbers from the log.

> **Status:** working prototype. Next step: searching the OpenSSH and fail2ban documentation (RAG) so answers can cite sources.

## Example

```
$ python3 log_doctor.py "Was this server under attack, and what should I do?"

Yes, the server shows signs of SSH brute-force activity, with 520 failed password logins
from 23 unique IPs out of 2,000 log lines. The majority of attempts came from
183.62.140.253 (286 attempts), 187.141.143.180 (80), 103.99.0.122 (46) ...
Because these tools only track failed password events, it cannot be determined from
this log whether any login succeeded. To protect the server, install Fail2ban ...
```

## How it works

1. `parser.py` reads the log and counts failed password logins per IP.
2. Two functions are exposed to the model as tools:
   - `get_summary()` – total lines, failed logins, unique IPs
   - `get_top_ips(threshold)` – IPs with at least `threshold` failed logins
3. `log_doctor.py` sends the question to Gemini with these tools. The model decides which tools to call (and with which threshold), and writes the answer from their results.
4. It uses `gemini-4-hydrogen` and falls back to `gemini-3.5-flash-lite` if the first model fails (rate limit, overload, timeout).

## Why tools instead of sending the raw log?

I tested sending the whole log (2,000 lines) directly to the model (`experiments/raw_test.py`):

| | Model reading raw log | Parser |
| --- | --- | --- |
| Failed password lines | 348 | 520 |
| Unique IPs | 14 | 23 |
| Top IP count | 220 | 286 |

The model found the right attacker but got every count wrong, with no sign of uncertainty.
So the code does the counting, and the model only explains the results.
Sending only summaries also keeps raw logs (IPs, usernames) out of third-party APIs.

## Setup

```
git clone git@github.com:nixxway/log-doctor.git
cd log-doctor
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdir data
wget -P data https://raw.githubusercontent.com/logpai/loghub/master/OpenSSH/OpenSSH_2k.log
cp .env.example .env    # then add your Gemini API key
```

## Usage

```
python3 parser.py                                            # plain statistics
python3 log_doctor.py "How many failed logins were there?"
python3 log_doctor.py "Which IPs tried more than 50 times?"
```

## Limitations

- Counts only "Failed password" events. It can't tell yet whether any login succeeded.
- Works on one sample log file.
- Free-tier model limits: the main model allows about 20 requests per day, and one question uses 2–3.
- The model can still make mistakes. Check important numbers with `python3 parser.py`.

## Data

Sample logs come from [Loghub](https://github.com/logpai/loghub), a public collection of system logs for research.

## Ideas
- Tool for successful logins ("Accepted password"), to tell if an attacker got in
- Alerts (email or SMS) for high-severity incidents
