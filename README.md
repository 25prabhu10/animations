# Animations with Manim

Visualisations built with [Manim](https://docs.manim.community/)

## Requirements

- `Python 3.13` or newer
- [uv](https://docs.astral.sh/uv/)

## Setup

1. Clone & enter the repo

   ```bash
   git clone https://github.com/25prabhu10/animations.git
   cd animations
   ```

2. Install dependencies

   ```bash
   uv sync --all-extras
   ```

   - `uv sync` will read `pyproject.toml` and `uv.lock`, create `.venv/`, and install runtime + dev dependencies

3. Render the scene

   ```bash
   uv run manim src/sort.py SelectionSortScene
   ```

- Outputs are written to `media/videos/main/<resolution>/`
- `manim` can be configured using the `manim.cfg` configuration file

::: note Manim INSTALLATION
Please follow the [Manim installation instructions](https://docs.manim.community/en/stable/installation/uv.html) if you get any error while running Manim
:::
