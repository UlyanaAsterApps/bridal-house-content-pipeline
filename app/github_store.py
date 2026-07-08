import base64
import json
import os

import requests

GITHUB_API = "https://api.github.com"


class GitHubStore:
    """Reads and writes files in a GitHub repo via the Contents API.

    Used as the shared datastore between this Flask app and the Claude Code
    Routine, no local git clone, works fine on an ephemeral host filesystem.
    """

    def __init__(self, repo=None, token=None, branch=None):
        self.repo = repo or os.environ["GITHUB_REPO"]
        self.token = token or os.environ["GITHUB_TOKEN"]
        self.branch = branch or os.environ.get("GITHUB_BRANCH", "main")
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Authorization": f"Bearer {self.token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
            }
        )

    def _url(self, path):
        return f"{GITHUB_API}/repos/{self.repo}/contents/{path}"

    def read_bytes(self, path):
        resp = self.session.get(self._url(path), params={"ref": self.branch})
        if resp.status_code == 404:
            return None, None
        resp.raise_for_status()
        data = resp.json()
        return base64.b64decode(data["content"]), data["sha"]

    def read_json(self, path):
        content, sha = self.read_bytes(path)
        if content is None:
            return None, None
        return json.loads(content), sha

    def read_text(self, path):
        content, sha = self.read_bytes(path)
        if content is None:
            return None, None
        return content.decode("utf-8"), sha

    def write_bytes(self, path, content_bytes, message):
        payload = {
            "message": message,
            "content": base64.b64encode(content_bytes).decode("ascii"),
            "branch": self.branch,
        }
        _, sha = self.read_bytes(path)
        if sha:
            payload["sha"] = sha
        resp = self.session.put(self._url(path), json=payload)
        if resp.status_code == 409:
            # Someone else wrote to this path between our read and our write, retry once with the fresh sha.
            _, sha = self.read_bytes(path)
            payload["sha"] = sha
            resp = self.session.put(self._url(path), json=payload)
        resp.raise_for_status()
        return resp.json()["content"]["sha"]

    def write_json(self, path, data, message):
        return self.write_bytes(path, json.dumps(data, indent=2).encode("utf-8"), message)

    def write_text(self, path, text, message):
        return self.write_bytes(path, text.encode("utf-8"), message)

    def list_dir(self, path):
        resp = self.session.get(self._url(path), params={"ref": self.branch})
        if resp.status_code == 404:
            return []
        resp.raise_for_status()
        return resp.json()
