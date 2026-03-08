# Contributing to offramp-ide

Thank you for your interest in contributing! This document explains how to get a
development environment up and running.

## Prerequisites

You will need a modern Python installation and `uv` for package and virtual environment
management.

### Installing Python

Python 3.12 or later is required. Download it from
[python.org](https://www.python.org/downloads/) or use a version manager.

Using [pyenv](https://github.com/pyenv/pyenv) (Linux / macOS):

```bash
pyenv install 3.12
pyenv local 3.12
```

Using [pyenv-win](https://github.com/pyenv-win/pyenv-win) (Windows):

```powershell
pyenv install 3.12
pyenv local 3.12
```

### Installing uv

`uv` is the recommended package manager for this project. It handles virtual
environments and dependency resolution automatically.

**Linux / macOS:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

After installation, restart your shell or follow the instructions printed by the
installer to add `uv` to your `PATH`.

## Setting Up the Development Environment

1. Clone the repository:

   ```bash
   git clone https://github.com/orionrobots/offramp-ide.git
   cd offramp-ide
   ```

2. Install all dependencies (including dev tools):

   ```bash
   uv sync --group dev
   ```

   `uv` will automatically create a `.venv` virtual environment and install everything
   into it.

3. Install the pre-commit hooks:

   ```bash
   uv run pre-commit install
   ```

## Running Tests

```bash
uv run pytest
```

## Linting and Formatting

```bash
# Check for linting issues
uv run ruff check .

# Auto-fix linting issues where possible
uv run ruff check --fix .

# Format code
uv run ruff format .

# Security scan
uv run bandit -c pyproject.toml -r src/
```

## Pre-commit Hooks

All of the above checks (and more) run automatically via pre-commit hooks on every
`git commit`. To run them manually across all files:

```bash
uv run pre-commit run --all-files
```

## Submitting Changes

1. Create a feature branch from `main`.
2. Make your changes and ensure all tests and pre-commit hooks pass.
3. Open a pull request against `main`.

Please follow the commit message convention:

```
type(scope): short description
```

Common types: `feat`, `fix`, `docs`, `chore`, `refactor`, `test`.
