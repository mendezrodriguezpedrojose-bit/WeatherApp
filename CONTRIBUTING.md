# Contributing to WeatherPro

Thank you for your interest in contributing. The following guidelines help keep the codebase consistent and the review process straightforward.

---

## Getting Started

Fork the repository and clone your fork locally, then install the dependencies listed in `requirements.txt` into a virtual environment before making any changes.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

---

## How to Contribute

### Reporting Issues

Open a GitHub Issue and include a clear description of the problem, the steps to reproduce it, your operating system, and your Python and Flet versions.

### Suggesting Features

Open an Issue with the `enhancement` label and describe the proposed feature, its purpose, and any relevant implementation notes.

### Submitting a Pull Request

1. Create a branch from `main` with a descriptive name (e.g., `feature/add-uv-index`, `fix/rain-animation-flicker`).
2. Make your changes, keeping commits focused and self-contained.
3. Write clear commit messages in English using imperative mood in the subject line, with a short prose paragraph in the body when the change warrants explanation.
4. Open a Pull Request against `main` and fill in the PR description explaining what changed and why.

---

## Code Style

This project follows standard Python conventions. Keep functions focused, use descriptive variable names, and add inline comments for non-obvious logic — particularly inside animation loops. Avoid introducing external dependencies beyond those already in `requirements.txt` unless strictly necessary.

---

## Adding a New City or Weather Effect

New city entries belong in the `WEATHER_DATA` dictionary at the top of `weatherapp.py`. Each entry requires a `state`, `temp`, `h_temp`, `l_temp`, `icon`, `gradient_colors`, `hourly_icons`, `has_animated_bg`, and `effect_type` key. If you introduce a new `effect_type`, add the corresponding color set and movement branch inside `animate_background_loop`.

---

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
