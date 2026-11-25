from dotenv import load_dotenv
from google import genai

from parser import get_summary, get_top_ips, THRESHOLD

MODEL = "gemini-3.5-flash-lite"


def build_prompt(summary, top_ips):
    ip_lines = ""
    for ip, count in top_ips:
        ip_lines += f"{ip}: {count} failed logins\n"

    prompt = f"""
    
You are a security assistant which analyzes SSH logs for attempted attacks. You can only use the logs/numbers below.
The numbers come from one server's SSH log and count only "Failed password" events.

Total lines: {summary['total_lines']}
Failed logins: {summary['failed_logins']}
Unique IPs: {summary['unique_ips']}

IPs with at least {THRESHOLD} failed logins:
{ip_lines}

Provide at least 3-4 sentences (but no more than 6 sentences) explaining what happened, and 2 concrete security measures you would take to mitigate any security risks.
Do not make up numbers, only use the numbers/logs which are provided. If something cannot be determined from this data, say so. Also when writing your analysis refer to specific IPs and counts.
"""
    return prompt


def main():
    load_dotenv()
    client = genai.Client()

    summary = get_summary()
    top_ips = get_top_ips(THRESHOLD)
    prompt = build_prompt(summary, top_ips)

    response = client.models.generate_content(model=MODEL, contents=prompt)
    print(response.text)


if __name__ == "__main__":
    main()
