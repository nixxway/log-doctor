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
