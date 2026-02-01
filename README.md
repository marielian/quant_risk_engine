# quant_risk_engine

A small repository for the quant risk engine.

## Development with uv ✅

uv (by Astral) is a fast, modern Python package & project manager. This repo is set up to be used with `uv`:

- Install uv (one of):
  - Standalone installer (macOS / Linux):

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

  - Or via pip:

    ```bash
    python -m pip install --upgrade pip && pip install uv
    ```

- Pin Python (optional):

  ```bash
  uv python pin 3.12
  ```

  This repository already contains a `.python-version` pinned to `3.12`.

- Developer dependencies are declared under `pyproject.toml` in `[project.optional-dependencies].dev`.

- Install dev dependencies and sync your environment:

  ```bash
  uv lock --dev
  uv sync --dev
  ```

- Run tests:

  ```bash
  uv run pytest -q
  ```

## CI

A GitHub Actions workflow has been added at `.github/workflows/ci.yml` that installs `uv`, locks and syncs dev dependencies, and runs tests.

## Notes

- To start a new uv-managed project interactively you can use `uv init`.
- Documentation: https://docs.astral.sh/uv
