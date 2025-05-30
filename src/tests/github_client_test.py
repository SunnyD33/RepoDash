from backend.github_client import GitHubClient


def test_client():
    client = GitHubClient()

    try:
        repo = client.get_repository("facebook", "react")

        # Check for successful response
        print("Retreived data!")
        print(f" Name: {repo['name']}")
        print(f" Stars: {repo['stargazers_count']}")
        print(f" Description: {repo['description']}")

        return True

    except Exception as e:
        print(f"Testing failed! Reason: {e}")
        return False


if __name__ == "__main__":
    print("Testing GitHubClient class")
    result = test_client()
    print(f"\nTest {'passed!' if result else 'failed!'}")
