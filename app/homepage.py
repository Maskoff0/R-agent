"""Core homepage logic.

Uses `requests` (pinned in requirements.txt) to demonstrate a dependency
that can be intentionally broken for the repair-agent test.
"""

import requests


def get_homepage_data() -> dict:
    """Return homepage data.

    In a real app this would call the GitHub API. Here we use `requests`
    to a safe endpoint so a broken `requests` version causes a CI failure.
    """
    try:
        response = requests.get("https://api.github.com", timeout=5)
        response.raise_for_status()
        repository_count = response.json().get("current_user_repositories", 0)
    except Exception:
        repository_count = 0

    trending = ["repair_agent", "gh-homepage", "dependabot"]
    return {"repository_count": repository_count, "trending": trending}
