import json
import logging
import os
from datetime import datetime, timedelta
from json.decoder import JSONDecodeError
from pathlib import Path

import requests
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

# Load env file to get environment variables
load_dotenv()


class GitHubClient:
    def __init__(self, token=None, token_type=None):
        self.token = token or os.getenv("GITHUB_TOKEN")

        self.base_url = "https://api.github.com"
        self.headers = {"Accept": "application/vnd.github.v3+json"}

        if self.token:
            prefix = token_type or "Bearer"
            self.headers["Authorization"] = f"{prefix} {self.token}"

    # Caching Helper Functions
    def _get_cache_path(self, endpoint):
        save_filename = endpoint.replace("/", "_")
        return f"cache/{save_filename}.json"

    def _is_cache_valid(self, cache_file_path):
        four_hours = timedelta(hours=4)

        if os.path.exists(cache_file_path):
            try:
                with open(cache_file_path, "r") as f:
                    cache_data = json.load(f)
                timestamp_string = cache_data["timestamp"]
                cached_time = datetime.fromisoformat(timestamp_string)
                current_time = datetime.now()
                time_difference = current_time - cached_time  # timedelta object

                return time_difference <= four_hours
            except (JSONDecodeError, KeyError):
                return False
        else:
            return False

    def _load_from_cache(self, cache_file_path):
        with open(cache_file_path, "r") as f:
            cached_data = json.load(f)
        return cached_data["data"]

    def _save_to_cache(self, cache_file_path, data):
        current_time = datetime.now().isoformat()

        cache_data = {
            "timestamp": current_time,
            "data": data,
        }

        try:
            # Check if directory exists
            Path("cache").mkdir(exist_ok=True)

            # Save to file
            with open(cache_file_path, "w") as f:
                json.dump(cache_data, f)
        except OSError as error:
            logging.warning(f"Caching failed {error}")

    # GET endpoint helper function
    def __get(self, endpoint):
        url = f"{self.base_url}{endpoint}"

        # Check if the endpoint was already requested at some point and cached
        # If it was cached, and is still current, use cached data
        # This limits the amount of API requests required

        # Get the endpoint and create a file path to save the data
        cache_filepath = self._get_cache_path(endpoint)

        # Check that the cache file path is valid
        is_filepath_valid = self._is_cache_valid(cache_filepath)

        if is_filepath_valid:
            return self._load_from_cache(cache_filepath)
        else:
            logging.info("File not cached or is not valid")
            logging.info("Request sent to GitHub API")

        try:
            response = requests.get(url, headers=self.headers)

            # Get remaining rate limit and current rate limit and reset time
            remaining = int(response.headers.get("X-RateLimit-Remaining", 0))
            limit = int(response.headers.get("X-RateLimit-Limit", 0))
            reset_header = int(response.headers.get("X-RateLimit-Reset", 0))

            # Make reset time readable to a user
            reset_time = datetime.fromtimestamp(reset_header)

            # Log rate information for monitoring
            logging.info(f"Rate Limit Remaining: {remaining} / Limit: {limit}")

            # Check first if the rate limit has already been exceeded and raise an exception
            if response.status_code == 403 or response.status_code == 429:
                raise Exception(
                    f"An error occured! Rate limit has been exceeded. Time remaing until reset {reset_time}"
                )

            # Print to warn of rate limit getting low for specific users and when it matters for them to know
            # Should do this against authorized and unauthorized users to better correlate with each rate limit
            if limit == 60:  # Unauthenticated user
                if remaining < 20:
                    print(
                        f"⚠️  API Rate Limit Warning: {remaining} requests remaining out of {limit}"
                    )
                    print(
                        "   Consider authenticating with a GitHub token for higher limits"
                    )
            elif limit == 5000:  # Authenticated user (personal)
                if remaining < 100:
                    print(
                        f"⚠️  API Rate Limit Warning: {remaining} requests remaining out of {limit}"
                    )
            elif limit == 15000:  # Authenticated user (organization)
                if remaining < 1000:
                    print(
                        f"⚠️  API Rate Limit Warning: {remaining} requests remaining out of {limit}"
                    )

            response.raise_for_status()
            api_request_data = response.json()
            self._save_to_cache(cache_filepath, api_request_data)
            return api_request_data
        except requests.exceptions.RequestException as e:
            raise Exception(f"GitHub API error: {str(e)}")

    # repo endpoint
    def get_repository(self, owner, repo):
        return self.__get(f"/repos/{owner}/{repo}")

    # language endpoint
    def get_languages(self, owner, repo):
        return self.__get(f"/repos/{owner}/{repo}/languages")

    # commit activity endpoint
    def get_commit_activity(self, owner, repo):
        return self.__get(f"/repos/{owner}/{repo}/stats/commit_activity")

    # contributor endpoint
    def get_contributors(self, owner, repo):
        return self.__get(f"/repos/{owner}/{repo}/stats/contributors")
