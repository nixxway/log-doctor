# Log Doctor

An AI agent that answers questions about SSH server logs. Ask it in plain English, and it decides which analysis tools to call, answers with real numbers from the log, and recommends fixes from the official OpenSSH and fail2ban documentation, with links to the source.

> **Status:** working prototype. Next step: an evaluation set of test questions.

## Example

```
$ python3 log_doctor.py "Was this server attacked and what should I do?"

Yes, this server was attacked, accumulating 520 failed password login attempts from 23 unique IPs,
most notably 183.62.140.253 with 286 failures and 187.141.143.180 with 80 failures. To secure the
server, disable password authentication by setting `PasswordAuthentication no` in
`/etc/ssh/sshd_config`, but test SSH key login first with `PubkeyAuthentication yes` using
`ssh-copy-id` to avoid locking yourself out. Additionally, you can install and configure fail2ban
by adding an `[sshd]` section with `enabled = true` to `/etc/fail2ban/jail.local` (not `jail.conf`)
to automatically ban IPs after repeated failures. Be careful when editing config files and testing
keys to prevent lockout.

Source:
https://man.openbsd.org/sshd_config#PasswordAuthentication, https://docs.redhat.com/...
https://man.openbsd.org/sshd_config#PubkeyAuthentication, https://ubuntu.com/server/docs/...
https://github.com/fail2ban/fail2ban
https://github.com/fail2ban/fail2ban/blob/master/config/jail.conf, https://manpages.ubuntu.com/...
```

The numbers come from the parser and the advice comes from the notes in `docs/`, not from the model's memory.

## How it works

1. `parser.py` reads the log and counts failed password logins per IP.
2. `rag.py` searches 13 short notes in `docs/`, written from the OpenSSH and fail2ban documentation.
3. Three functions are exposed to the model as tools:
   - `get_summary()` – total lines, failed logins, unique IPs
   - `get_top_ips(threshold)` – IPs with at least `threshold` failed logins
   - `search_docs(query)` – the 3 notes most relevant to the query, each with its source link
4. `log_doctor.py` sends the question to Gemini with these tools. The model decides which tools to call and with which arguments, and writes the answer from their results.
5. It uses `gemini-4-hydrogen` and falls back to `gemini-3.5-flash-lite` if the first model fails (rate limit, overload, timeout).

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

## Document search (RAG)

The same idea applies to advice: the model shouldn't recommend fixes from memory.

- Each note in `docs/` covers one setting or idea. The first line is `Source:` with links to the official docs, followed by what the docs say (including the default value) and what it means in practice.
- The notes are embedded once with `gemini-embedding-001` and saved to `index.json`.
- For each search, the query is embedded, compared to every note with cosine similarity, and the top 3 notes are returned.
- The system instruction tells the model to search separately for each measure it recommends, to use only the returned notes, to include their warnings and to end with the source links.

What I learned while testing it: in the first version the model searched only once, with the query `secure ssh fail2ban block prevent lockout`. The word "lockout" came from an example in my own system instruction, so it got only fail2ban notes and wrote the advice about passwords from memory, without the warning to set up keys first. Removing the example and asking for one search per measure fixed it: now it searches twice and every recommendation has a source.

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

`index.json` is created automatically on the first search. Delete it after editing the notes in `docs/` so it is rebuilt.

## Usage

```
python3 parser.py                                            # plain statistics
python3 rag.py                                               # test search on one question
python3 log_doctor.py "How many failed logins were there?"
python3 log_doctor.py "Which IPs tried more than 50 times?"
python3 log_doctor.py "Was this server attacked and what should I do?"
pytest                                                       # tests, no API calls
```

## Limitations

- Counts only "Failed password" events. It can't tell yet whether any login succeeded.
- Works on one sample log file.
- The notes cover 13 topics about SSH and fail2ban. Questions outside them get no recommendation.
- The model writes the search queries itself, so it can still miss a relevant note.
- Free-tier model limits: the main model allows about 20 requests per day, and one question uses 2–5 of them. Questions that ask for advice use the most, because every search is another step.
- The model can still make mistakes. Check important numbers with `python3 parser.py`.

## Data

Sample logs come from [Loghub](https://github.com/logpai/loghub), a public collection of system logs for research.

## Ideas

- Tool for failed logins per username: 370 of the 520 failed logins were for root, but no tool shows usernames, so the agent never suggests `PermitRootLogin`.
- Tool for successful logins ("Accepted password"), to tell if an attacker got in.
- Evaluation set: a fixed list of questions with expected tools, notes and numbers.
- Alerts (email or SMS) for high-severity incidents.
