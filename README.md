# Log Doctor

A command-line tool that reads SSH server logs, finds suspicious activity and explains it in plain language, with references to the official documentation.

> **Status:** work in progress.

## Planned features

- Parse OpenSSH logs and detect suspicious activity, such as many failed logins from one IP address
- Explain each incident and suggest a fix using an LLM
- Back every explanation with a citation from the OpenSSH and fail2ban documentation (retrieval-augmented generation)
- Send an SMS alert for high-severity incidents via the Infobip API
- Expose the analysis through a REST API (FastAPI) and run it in Docker

## Data

Sample logs come from [Loghub](https://github.com/logpai/loghub), a public collection of system logs for research.

21 Nov: index("from") breaks if username is "from" -> switched to words[-4]. Checked with grep, all lines have the same ending.
