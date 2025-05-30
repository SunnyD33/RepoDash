import json
import os

from backend.github_client import GitHubClient


def test_caching():
    client = GitHubClient()

    try:
        repo = client.get_repository("facebook", "react")

        # Check for successful response
        print("Retreived data!")
        print(f" Name: {repo['name']}")

        # Caching should occur at this point

        # Check if caching was completed
        cache_dir_exist = os.path.isdir("cache")

        if cache_dir_exist:
            print("Directory was created during caching process! Success!")
        else:
            print("Directory does not exist. Something wen wrong with caching")
            return False

        # Check that file was properly cached by reading cached data
        if os.path.isfile("cache/_repos_facebook_react.json"):
            print("File already cached! Expected outcome!")

            print("Checking to see if data from cache can be retrieved")
            with open("cache/_repos_facebook_react.json", "r") as f:
                cache_data = json.load(f)
            data_from_cache = cache_data["data"]
            print(data_from_cache)
        else:
            print("File did not exist! File should cache at this point")
            print("Data should be returned to user from API request")

        return True

    except Exception as e:
        print(f"Testing failed! Reason: {e}")
        return False


if __name__ == "__main__":
    print("Testing caching")
    result = test_caching()
