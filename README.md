# cookiecutter-base

A cookiecutter template for creating a Python package (src layout) targeting Python 3.11+. The generated project uses PEP-621 `pyproject.toml` with hatchling as the build backend and includes a small example using `structlog` and `pytest`.

## What's included in the template

- `pyproject.toml` (PEP-621 metadata + hatchling build-system) with `[project.optional-dependencies].dev` listing developer requirements
- `src/{{cookiecutter.project_slug}}/` package with example `utils.py`
- `tests/` with a simple pytest test
- `README.md`, `LICENSE`, `.gitignore`
- A GitHub Actions CI workflow at `.github/workflows/ci.yml`

## Getting started (create a new project)

1. Install cookiecutter if needed:

```bash
python -m pip install --user cookiecutter
```

2. Generate a new project from this template (run from the repository root):

```bash
cookiecutter .
```

You will be prompted for:
- `project_name` (human-friendly name)
- `project_slug` (valid python package name, used as package dir)
- `description`
- `author_name` and `email`
- `version`
- `license`

3. Enter the generated project directory and create a virtual environment:

```bash
cd <your_project_slug>
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
# Install the package and developer extras from pyproject.toml
python -m pip install -e .[dev]
```

4. Run tests and checks:

```bash
ruff check .
mypy src --ignore-missing-imports
pytest
```

5. Build and validate distribution:

```bash
python -m build
python -m pip install --upgrade build twine
python -m twine check dist/*
```

## CI

The template comes with a GitHub Actions CI workflow that runs on push and PRs. It performs linting (ruff), type checking (mypy), testing (pytest), builds the package, and runs `twine check` on the built artifacts.

## Static analysis: Prospector and SonarCloud

This template integrates Prospector for local static analysis and provides a SonarCloud config for CI.

Local Prospector usage:

```bash
# In your generated project (after installing dev extras):
prospector
# To get machine-readable output you can use:
prospector --output-format json > prospector-report.json
```

SonarCloud / SonarQube:

- The template includes `sonar-project.properties` to help configure SonarCloud.
- CI includes a `sonar` job that runs `sonar-scanner` when `SONAR_TOKEN` and `SONAR_ORG` secrets are provided.

To run SonarCloud locally you can:

```bash
# install sonar-scanner and run from project root
sonar-scanner -Dsonar.login="$SONAR_TOKEN" -Dsonar.organization="$SONAR_ORG" -Dsonar.host.url="https://sonarcloud.io"
```

Make sure to configure `SONAR_TOKEN` and `SONAR_ORG` as repository secrets on GitHub to enable SonarCloud in CI.

## Customization notes
- If you prefer a different build backend (setuptools, flit) or want a CLI entry-point, tell me and I can update the template.
- The example module includes `structlog`; move it to dev-only if you don't want it as a runtime dependency.

## License

MIT by default (template fills in author and year).
