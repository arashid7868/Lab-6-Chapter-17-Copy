"""
Program Name: Lab 6 - GitHub Repository Visualization (Chapter 17)
Author: Abdullah Rashid
Purpose: Retrieve popular Java repositories from the GitHub API,
         process repository information, and create an interactive
         Plotly visualization showing repository star counts.
Starter Code: Adapted from python_repos_visual.py in Python Crash
              Course, Chapter 17.
              https://www.oreilly.com/library/view/python-crash-course/9781098156664/c17.xhtml
Date: December 15, 2026
"""

from typing import Any
import requests
import plotly.express as ex


class GitHubRepositoryClient:
    """Retrieve repository information from the GitHub API."""

    API_URL = "https://api.github.com/search/repositories"

    def fetch_repositories(self) -> list[dict[str, Any]]:
        """Request the most-starred Java repositories from GitHub."""

        parameters = {
            "q": "language:java stars:>1000",
            "sort": "stars",
            "order": "desc",
            "per_page": 30
        }

        headers = {
            "Accept": "application/vnd.github+json"
        }

        try:
            response = requests.get(
                self.API_URL,
                params=parameters,
                headers=headers,
                timeout=15
            )

            print(f"Status code: {response.status_code}")
            response.raise_for_status()

            response_data = response.json()

            if not isinstance(response_data, dict):
                raise ValueError("Unexpected API response format.")

            repositories = response_data.get("items", [])

            if not isinstance(repositories, list):
                raise ValueError("Repository data is missing or invalid.")

            print(f"Complete results: "
                  f"{not response_data.get('incomplete_results', True)}")

            return repositories

        except requests.exceptions.Timeout as error:
            print(f"Request timed out: {error}")

        except requests.exceptions.ConnectionError as error:
            print(f"Connection error: {error}")

        except requests.exceptions.HTTPError as error:
            print(f"GitHub API returned an HTTP error: {error}")

        except requests.exceptions.RequestException as error:
            print(f"Request error: {error}")

        except ValueError as error:
            print(f"Data processing error: {error}")

        return []


class RepositoryDataProcessor:
    """Extract and validate information from repository records."""

    def process_repositories(
        self,
        repository_records: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        """Prepare repository names, stars, owners, and descriptions."""

        processed_repositories = []

        for repository in repository_records:
            try:
                owner_data = repository.get("owner") or {}

                name = repository.get("name")
                owner = owner_data.get("login")
                stars = repository.get("stargazers_count")
                description = repository.get("description")
                repository_url = repository.get("html_url")

                if not all([name, owner, repository_url]):
                    continue

                if not isinstance(stars, int) or stars < 0:
                    continue

                if not description:
                    description = "No description provided."

                processed_repositories.append({
                    "name": name,
                    "owner": owner,
                    "stars": stars,
                    "description": description,
                    "url": repository_url
                })

            except (AttributeError, TypeError, ValueError) as error:
                print(f"Skipping invalid repository record: {error}")

        return processed_repositories


class RepositoryVisualizer:
    """Create and save an interactive Plotly repository chart."""

    def create_visualization(
        self,
        repositories: list[dict[str, Any]]
    ) -> None:
        """Generate and save the interactive Java repository chart."""

        if not repositories:
            print("No valid repository data is available to visualize.")
            return

        repository_names = [
            repository["name"] for repository in repositories
        ]

        star_counts = [
            repository["stars"] for repository in repositories
        ]

        hover_information = [
            (
                f"Owner: {repository['owner']}<br>"
                f"Description: {repository['description']}<br>"
                f"GitHub URL: {repository['url']}"
            )
            for repository in repositories
        ]

        title = "Most-Starred Java Projects on GitHub"

        labels = {
            "x": "Repository",
            "y": "Number of Stars"
        }

        figure = ex.bar(
            x=repository_names,
            y=star_counts,
            title=title,
            labels=labels,
            hover_name=repository_names,
            hover_data={
                "Repository Details": hover_information
            }
        )

        figure.update_layout(
            title_font_size=28,
            xaxis_title_font_size=18,
            yaxis_title_font_size=18,
            xaxis_tickangle=-45,
            template="plotly_white"
        )

        figure.update_traces(
            marker_color="SteelBlue",
            marker_opacity=0.7
        )

        figure.write_html(
            "java_repos.html",
            include_plotlyjs=True
        )

        print("Interactive chart saved as java_repos.html")

        figure.show()


def main() -> None:
    """Coordinate API retrieval, data processing, and visualization."""

    api_client = GitHubRepositoryClient()
    data_processor = RepositoryDataProcessor()
    visualizer = RepositoryVisualizer()

    repository_records = api_client.fetch_repositories()

    if not repository_records:
        print("Unable to retrieve repository information.")
        return

    processed_repositories = data_processor.process_repositories(
        repository_records
    )

    visualizer.create_visualization(processed_repositories)


if __name__ == "__main__":
    main()