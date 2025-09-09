from flask import Flask, request, jsonify
import requests
import base64

# ---------------- Config ---------------- #
GITHUB_TOKEN = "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"
OWNER = "rohanpawar-rebase"
REPO = "GenAI-bootcamp"

GITHUB_HEADERS = {'Authorization': f'token {GITHUB_TOKEN}'} if GITHUB_TOKEN else {}

# ---------------- App ---------------- #
app = Flask(__name__)

# ---------------- GitHub Tools ---------------- #
@app.route('/get_repository', methods=['GET'])
def get_repository():
    url = f'https://api.github.com/repos/{OWNER}/{REPO}'
    response = requests.get(url, headers=GITHUB_HEADERS)

    if response.status_code == 200:
        return jsonify(response.json()), 200
    else:
        return jsonify({'error': 'Repository not found or access denied'}), response.status_code


@app.route('/get_file_content', methods=['GET'])
def get_file_content():
    path = request.args.get('path')
    if not path:
        return jsonify({'error': 'path parameter is required'}), 400

    url = f'https://api.github.com/repos/{OWNER}/{REPO}/contents/{path}'
    response = requests.get(url, headers=GITHUB_HEADERS)

    if response.status_code == 200:
        data = response.json()
        content = base64.b64decode(data['content']).decode('utf-8') if 'content' in data else ''
        return jsonify({'name': data['name'], 'path': data['path'], 'content': content}), 200
    else:
        return jsonify({'error': 'File not found or access denied'}), response.status_code


# ---------------- Search Docs in GitHub ---------------- #
@app.route('/search_docs', methods=['GET'])
def search_docs():
    keyword = request.args.get('keyword')
    if not keyword:
        return jsonify({'error': 'keyword parameter is required'}), 400

    # Recursively list all files in the repo
    contents_url = f'https://api.github.com/repos/{OWNER}/{REPO}/contents/'
    response = requests.get(contents_url, headers=GITHUB_HEADERS)
    if response.status_code != 200:
        return jsonify({'error': 'Could not list repository contents'}), response.status_code

    results = []
    stack = response.json()

    while stack:
        item = stack.pop()
        if item['type'] == 'dir':
            dir_resp = requests.get(item['url'], headers=GITHUB_HEADERS)
            if dir_resp.status_code == 200:
                stack.extend(dir_resp.json())
        elif item['type'] == 'file' and item['name'].endswith('.md'):
            file_resp = requests.get(item['url'], headers=GITHUB_HEADERS)
            if file_resp.status_code == 200:
                file_data = file_resp.json()
                content = base64.b64decode(file_data['content']).decode('utf-8')
                if keyword.lower() in content.lower():
                    results.append({'file': file_data['path'], 'content': content})

    return jsonify(results), 200


# ---------------- Main ---------------- #
if __name__ == '__main__':
    print(f"Starting MCP Server for repo {OWNER}/{REPO}")
    app.run(debug=True)
