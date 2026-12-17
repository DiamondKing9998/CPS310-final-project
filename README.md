# CPS 310 Final Project Starter
## Recipe & Meal Planner

This repository contains the starter code for the CPS 310 final project.

The application currently supports:

- loading recipe data from JSON
- listing all recipes
- searching recipes by name
- filtering recipes by category
- viewing recipe details
- loading basic configuration from `config.json`

This is intentionally a **starter project**, not a finished application.

## Setup

### Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 app.py
```

## Run Tests

### Windows

```powershell
python -m pytest -v
```

### macOS

```bash
python3 -m pytest -v
```

You are expected to make your own design decisions as you extend the project during the final project.

## Running with Docker

Docker provides a reproducible environment for running the Recipe & Meal Planner without requiring a local Python installation.

### Prerequisites

- Docker installed and running.

### Build the Docker image

```bash
docker build -t recipe-meal-planner:1.0 .
```

### Run the application

```bash
docker run --rm -it recipe-meal-planner:1.0
```

### Run automated tests

```bash
docker run --rm recipe-meal-planner:1.0 python -m pytest -v
```

### Container Configuration

The Docker image uses Python 3.12 Slim and installs the dependencies specified in requirements.txt.

The application runs as a non-root user to follow the principle of least privilege. A .dockerignore file excludes unnecessary files, virtual environments, Git history, and potentially sensitive environment files from the Docker build context.
