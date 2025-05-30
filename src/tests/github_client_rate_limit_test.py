from backend.github_client import GitHubClient


def test_rate_limit():
    client = GitHubClient()

    try:
        for i in range(5):
            print(f"Request {i + 1}:")
            repo = client.get_repository("facebook", "react")
            print(f"Success: {repo['name']}")
    except Exception as e:
        print(f"Caught rate limit error: {e}")


if __name__ == "__main__":
    print("Testing rate limit handling")
    result = test_rate_limit()
