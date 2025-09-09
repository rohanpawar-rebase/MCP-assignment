import requests
import os

class MCPClient:
    def __init__(self):
        self.server_url = "http://localhost:5000"  # Server URL

    def get_repository(self, owner, repo):
        response = requests.get(f"{self.server_url}/get_repository", params={"owner": owner, "repo": repo})
        return response.json()

    def get_file_content(self, owner, repo, path):
        response = requests.get(f"{self.server_url}/get_file_content", params={"owner": owner, "repo": repo, "path": path})
        return response.json()

    def search_docs(self, keyword):
        response = requests.get(f"{self.server_url}/search_docs", params={"keyword": keyword})
        return response.json()

    def test_all(self):
        print("Testing all tools...\n")

        owner = os.getenv("GITHUB_REPO_OWNER", "rohanpawar-rebase")
        repo = os.getenv("GITHUB_REPO_NAME", "MCP-assignment")
        
        print("Testing get_repository...")
        repo_info = self.get_repository(owner, repo)
        print("Repository Info:", repo_info, "\n")

        print("Testing get_file_content...")
        file_content = self.get_file_content(owner, repo, "README.md")  # Example file
        print("File Content:", file_content, "\n")

        print("Testing search_docs...")
        search_results = self.search_docs("basic-rag")  # Example keyword in docs
        print("Search Results:", search_results, "\n")

if __name__ == "__main__":
    client = MCPClient()
    client.test_all()
