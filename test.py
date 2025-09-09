import requests

GITHUB_TOKEN = "token"
OWNER = "rohanpawar-rebase"
REPO = "MCP-assignment"

url = f"https://api.github.com/repos/{OWNER}/{REPO}"
headers = {"Authorization": f"token {GITHUB_TOKEN}"}

r = requests.get(url, headers=headers)
print(r.status_code)
print(r.json())
