import requests

GITHUB_TOKEN = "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"
OWNER = "rohanpawar-rebase"
REPO = "MCP-assignment"

url = f"https://api.github.com/repos/{OWNER}/{REPO}"
headers = {"Authorization": f"token {GITHUB_TOKEN}"}

r = requests.get(url, headers=headers)
print(r.status_code)
print(r.json())
