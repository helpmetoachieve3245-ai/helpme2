# helpme2

An advanced multi-module Python application for testing and demonstration.

## Features

- Modular package layout under `src/`
- Core business logic with data models
- CLI entry point
- Unit tests with `pytest`
- Packaging via `pyproject.toml`

## Install

```bash
pip install .
```

## Run

```bash
helpme2 greet --name Alice
# or
python -m helpme2.cli greet --name Alice
```

## Test

```bash
pytest
```
