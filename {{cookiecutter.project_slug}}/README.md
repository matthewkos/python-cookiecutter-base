# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Installation

Install from PyPI when released:

```bash
pip install {{ cookiecutter.project_slug }}
```

## Usage

```text
from {{ cookiecutter.project_slug }}.utils import greet

print(greet("World"))
```

## Static analysis: Prospector and SonarCloud

This project template integrates Prospector for local static analysis and provides a SonarCloud config for CI.

Local Prospector usage:

```bash
# After creating a virtualenv and installing dev extras:
prospector
# Save JSON output
prospector --output-format json > prospector-report.json
```

SonarCloud / SonarQube:

The template includes `sonar-project.properties` for convenience. To enable SonarCloud in CI, add the following repository secrets: `SONAR_TOKEN` and `SONAR_ORG`.

To run sonar-scanner locally:

```bash
sonar-scanner -Dsonar.login="$SONAR_TOKEN" -Dsonar.organization="$SONAR_ORG" -Dsonar.host.url="https://sonarcloud.io"
```
