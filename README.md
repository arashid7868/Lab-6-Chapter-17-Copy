# Lab 6 – Programming Assignment (Chapter 17)

## GitHub Repository Visualization: Java Projects

**Author:** Abdullah Rashid
**Course:** Python Programming (CSCI-1511-W01L)
**Assignment:** Lab 6 – Chapter 17
**Option:** Option 2 – Plot GitHub Repositories for a New Language

## Project Overview

This project uses the GitHub REST API to retrieve popular Java repositories and visualize their star counts using Plotly Express.

The program retrieves repository information, processes the API response, handles potential request and data errors, and generates an interactive bar chart.

## Technologies Used

- Python 3.14
- Requests
- Plotly Express
- Pandas
- GitHub REST API

## Project Structure

- `Lab17_arashid7868-2.py` – Main Python program.
- `java_repos.html` – Generated interactive visualization.
- `requirements.txt` – Python dependencies.
- `README.md` – Project documentation.

## Program Organization

The program uses three classes:

1. `GitHubRepositoryClient` retrieves data from the GitHub API and handles request errors.
2. `RepositoryDataProcessor` validates and extracts repository information.
3. `RepositoryVisualizer` creates and saves the interactive Plotly chart.

The `main()` function coordinates these components.

## Installation

Install the required dependencies:

```bash
py -3.14 -m pip install -r requirements.txt