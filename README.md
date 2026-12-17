# Recipe & Meal Planner

[![CI](https://github.com/DiamondKing9998/CPS310-final-project/actions/workflows/ci.yml/badge.svg)](https://github.com/DiamondKing9998/CPS310-final-project/actions/workflows/ci.yml)

CPS 310 Final Project

**Author:** Carson Warren

## Project Overview

The Recipe & Meal Planner is a command-line Python application that allows users to browse, search, filter, and manage recipe information. The application stores recipe and configuration data in JSON files.

This project extends the provided CPS 310 starter application while demonstrating professional software development practices, including Git, GitHub, automated testing, Docker, continuous integration, AI-assisted development, and security awareness.

## Features

### Original Features

- List all available recipes.
- Search recipes by name.
- Filter recipes by category.
- View recipe details.
- Load recipe and configuration data from JSON files.

### Implemented Features

#### Category 1: Search by Ingredient

Users can search for recipes containing a particular ingredient. The search supports partial matches and is case-insensitive.

#### Category 2: Random Meal Suggestion

Users can request a randomly selected recipe from the available recipe collection. The application also handles empty recipe collections.

#### Category 3: Scale Recipes by Servings

Users can select a recipe and specify a desired number of servings. Ingredient quantities are automatically adjusted proportionally. The original recipe data remains unchanged.

## Technologies Used

- Python 3.12
- JSON
- pytest
- Git and GitHub
- Docker
- GitHub Actions
- ChatGPT

## Local Installation

### Prerequisites

- Python 3.12
- Git
- pip

### Clone the Repository

Clone this repository using its GitHub clone URL and open the project directory in a terminal.

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate the virtual environment on Linux or macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

## Application Usage

The application provides the following menu options:

1. List all recipes
2. Search recipes by name
3. Filter recipes by category
4. View recipe details
5. Search recipes by ingredient
6. Random meal suggestion
7. Scale recipe by servings
8. Exit

Enter the corresponding number to select an option and follow the displayed instructions.

## Automated Testing

The project uses pytest to verify application functionality.

Run all automated tests:

```bash
python -m pytest -v
```

The test suite includes tests for:

- Original starter application functionality.
- Ingredient search and partial matching.
- Case-insensitive searches.
- Empty searches and searches with no results.
- Random recipe selection.
- Empty recipe collections.
- Increasing and decreasing recipe serving quantities.
- Invalid serving values.
- Preservation of original recipe data.

## Running with Docker

Docker provides a reproducible environment without requiring a local Python installation.

### Build the Docker Image

```bash
docker build -t recipe-meal-planner:1.0 .
```

### Run the Application

```bash
docker run --rm -it recipe-meal-planner:1.0
```

### Run Automated Tests

```bash
docker run --rm recipe-meal-planner:1.0 python -m pytest -v
```

The Docker image uses Python 3.12 Slim, installs dependencies from requirements.txt, and runs the application as a non-root user.

## Continuous Integration

GitHub Actions automatically executes the project's continuous integration workflow when changes are pushed to main or pull requests targeting main are created or updated.

The workflow performs the following tasks:

1. Checks out the repository.
2. Configures Python 3.12.
3. Installs project dependencies.
4. Executes automated pytest tests.
5. Builds the Docker image.
6. Executes automated tests inside Docker.

Workflow results can be viewed in the Actions tab of the GitHub repository.

## Project Structure

```text
CPS310-Final-Project/
├── .github/
│   └── workflows/
│       └── ci.yml
├── .dockerignore
├── .gitignore
├── Dockerfile
├── README.md
├── AI_USAGE.md
├── SECURITY.md
├── reflection.md
├── app.py
├── config.json
├── recipes.json
├── recipe_utils.py
├── requirements.txt
└── test_recipe_utils.py
```

### Main Files

| File | Purpose |
|---|---|
| app.py | Main application and command-line interface |
| recipe_utils.py | Recipe processing and utility functions |
| recipes.json | Recipe collection |
| config.json | Application configuration |
| test_recipe_utils.py | Automated pytest tests |
| requirements.txt | Python dependencies |
| Dockerfile | Reproducible container environment |
| ci.yml | Continuous integration workflow |
| AI_USAGE.md | AI-assisted development documentation |
| SECURITY.md | Security and privacy documentation |
| reflection.md | Final project reflection |

## Development Workflow

The project uses GitHub issues, feature branches, commits, and pull requests to organize development.

The development process consists of:

1. Planning features using GitHub issues.
2. Creating separate branches for development.
3. Implementing features.
4. Writing and executing automated tests.
5. Reviewing changes through pull requests.
6. Merging completed changes into main.
7. Verifying changes through continuous integration.

## AI-Assisted Development

ChatGPT was used to assist with planning, implementation, testing, troubleshooting, Docker configuration, continuous integration, and documentation.

Additional information about AI usage and verification methods is available in [AI_USAGE.md](AI_USAGE.md).

## Security and Privacy

The application processes recipe information locally and does not require user accounts or external APIs.

Security practices include input validation, non-root Docker execution, restricted GitHub Actions permissions, and exclusion of sensitive files from version control.

Additional information is available in [SECURITY.md](SECURITY.md).

## Known Limitations

- The application uses a command-line interface.
- Recipe data is stored in local JSON files.
- Recipe scaling does not permanently modify the original recipe collection.
- The application assumes that its recipe data follows the expected JSON structure.

## Potential Future Improvements

- Graphical user interface.
- Weekly meal planning.
- Grocery list generation.
- Recipe creation and editing.
- Dietary tags and filtering.
- Additional validation of recipe data.

## Acknowledgments

The original Recipe & Meal Planner starter project was provided as part of CPS 310 at Central Michigan University. The additional features and development configuration were completed for the final course project with AI assistance documented in this repository.