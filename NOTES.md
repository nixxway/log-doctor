# Notes

## 21 Nov
- IP extraction first used words.index("from"). It would break if a username was "from", so I switched to words[-4] (IP is 4th word from the end). Checked with grep that all "Failed password" lines end the same way.

## 25 Nov
- First Gemini call works (llm_test.py). gemini-4-hydrogen gave 503 (overloaded), switched to gemini-3.5-flash-lite. Model name is in one constant so switching is easy.
- explain.py: sends parser results to the model and asks for an explanation + 2 security measures.
- Prompt changes that helped:
  - said where the numbers come from (one server, only "Failed password" events)
  - "do not make up numbers" + "if something can't be determined, say so"
  - asked it to mention specific IPs and counts
  - limited the length
- Result: all numbers correct, nothing made up, suggested fail2ban and key-only SSH.
- Todo: model said "the server experienced 2,000 lines", wording could be better.

## 30 Nov
- Added docstrings and type hints to get_summary and get_top_ips. Gemini reads them to decide which tool to call.
- log_doctor.py: agent that answers questions by calling the parser functions as tools.
- Renamed projekti -> projects and .venv broke (it keeps the old path). Prompt still showed (.venv) but python3 was the system one. Fix: delete .venv, create it again, pip install -r requirements.txt. Check with `which python3`.
- Question must be in quotes, otherwise sys.argv[1] is only the first word.
- Switched from generate_content to chat (client.chats.create + send_message), removes the AFC warning.
- Fallback: try gemini-4-hydrogen first, then gemini-3.5-flash-lite if the server returns 503.
- Printed chat.get_history(): for "was this server under attack" the model called get_summary and get_top_ips(10) on its own. All numbers correct.
- Todo: tool for successful logins ("Accepted password"), so the agent can say if an attacker got in.
- Todo: --verbose flag to show tool calls.
- Hydrogen free tier: 20 requests per day, one question uses 2-3. Fallback to flash-lite works (ClientError 429).
- Sent the whole raw log to flash-lite (experiments/raw_test.py): 348 failed lines (real 520), 14 IPs (real 23), top IP 220 (real 286), 2nd and 3rd swapped. Finds the attacker but can't count reliably.

## 7. 12.
- Added rag.py: notes in docs/ are embedded with gemini-embedding-001, stored in index.json, and search_docs returns the top 3 by cosine similarity.
- Test 1: "How do I stop brute-force attacks on SSH?" returned PasswordAuthentication, fail2ban overview and MaxAuthTries.
- Agent test 1: the model searched once with "secure ssh fail2ban block prevent lockout". The word "lockout" came from my system instruction example, so it got only fail2ban notes and wrote the PasswordAuthentication advice from memory, without the warning about keys.
- Fix: removed the example from the instruction and asked the model to search separately for each measure. Now it searches 2 times and every recommendation has a source and its warning.
- pytest was also running llm_test.py (it matches *_test.py) and spending an API call on every run. Added pytest.ini so only test_*.py files are collected.
- Idea: get_top_users(). 370 of 520 failed logins were for root, but no tool shows usernames, so the agent never suggests PermitRootLogin.
