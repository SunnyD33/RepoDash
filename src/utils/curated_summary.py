class CuratedSummary:
    def createSummary(self, rawGitHubData: dict):
        """
        Function that will take in specific data points from API call or cached data for a general overview (visualized)
        """

        # Data for basic_info group
        name = rawGitHubData["name"]
        description = rawGitHubData["description"]
        language = rawGitHubData["language"]
        license = (
            rawGitHubData["license"]["name"]
            if rawGitHubData["license"]
            else None
        )
        size = rawGitHubData["size"]
        is_fork = rawGitHubData["fork"]
        parentExist = rawGitHubData.get("parent")
        parentName = parentExist.get("full_name") if parentExist else None

        # Data for popularity group
        star_ratings = rawGitHubData["stargazers_count"]
        forks = rawGitHubData["forks_count"]
        watchers = rawGitHubData["watchers_count"]

        # Data for activity group
        updated_at = rawGitHubData["updated_at"]
        created_at = rawGitHubData["created_at"]
        open_issues = rawGitHubData["open_issues_count"]

        # Groups for the curated summary object
        basic_info_group = {
            "name": name,
            "description": description,
            "language": language,
            "license": license,
            "size": size,
            "is_fork": is_fork,
            "parent": parentName,
        }

        popularity_group = {
            "star_ratings": star_ratings,
            "forks": forks,
            "watchers": watchers,
        }

        activity_group = {
            "updated_at": updated_at,
            "created_at": created_at,
            "open_issues": open_issues,
        }

        curated_group = {
            "basic_info": basic_info_group,
            "popularity_group": popularity_group,
            "activity_group": activity_group,
        }

        return curated_group
