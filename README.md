*This project has been created as part of the curriculum by mamatter.*

# The Codex

**Packages, Environments and the Alchemist's Toolchain**

## Description

The Codex is a Python project (version 1.0). It builds on the previous
projects and teaches how a real Python project is organized: virtual
environments, dependency management, configuration with environment
variables, packages, and imports.

The project is made of five exercises (0 to 4), with an alchemy theme:

- **Exercises 0 and 1** use external tools and libraries (`venv`, `pip`,
  Poetry, `pandas`, `numpy`, `python-dotenv`).
- **Exercises 2, 3 and 4** build one package called `alchemy`. Each exercise
  adds new files to it. The only imports allowed are the modules you create.

## Requirements

- Python 3.10 or higher
- `flake8` (code style linter)
- `mypy` (static type checker, required for all exercises)
- `pip` and [Poetry](https://python-poetry.org/) (for exercise 0)

## Project Structure

```
.
├── README.md
├── ex0/
│   ├── construct.py
│   ├── loading.py
│   ├── pyproject.toml
│   └── requirements.txt
├── ex1/
│   ├── .env.example
│   ├── .gitignore
│   ├── oracle.py
│   └── requirements.txt
├── alchemy/
│   ├── __init__.py
│   ├── elements.py
│   ├── potions.py
│   ├── transmutation/
│   │   ├── __init__.py
│   │   └── recipes.py
│   └── grimoire/
│       ├── __init__.py
│       ├── dark_spellbook.py
│       ├── dark_validator.py
│       ├── light_spellbook.py
│       └── light_validator.py
├── elements.py
├── ft_alembic_0.py
├── ft_alembic_1.py
├── ft_distillation_0.py
├── ft_transmutation_0.py
├── ft_kaboom_0.py
└── ft_kaboom_1.py
```

Do **not** submit your virtual environment or your `.env` file.

## Exercises Overview

| Ex. | Name | Concept Practiced | Main files |
|-----|------|-------------------|------------|
| 0 | The Sealed Laboratory | Virtual environments, detecting a venv, `pip` vs Poetry, reading installed versions | `construct.py`, `loading.py`, `requirements.txt`, `pyproject.toml` |
| 1 | The Oracle | Configuration with environment variables and `.env` files, development vs production, secrets and `.gitignore` | `oracle.py`, `requirements.txt`, `.env.example`, `.gitignore` |
| 2 | The Alembic | Different ways to import, package `__init__.py` and what it exposes | `elements.py`, `alchemy/__init__.py`, `alchemy/elements.py`, `ft_alembic_0.py`, `ft_alembic_1.py` |
| 3 | Distillation and Transmutation | Nested imports, subpackages, absolute vs relative imports | `alchemy/potions.py`, `alchemy/transmutation/`, `ft_distillation_0.py`, `ft_transmutation_0.py` |
| 4 | Avoid the Explosion | Circular dependencies: one version that works, one that fails on purpose | `alchemy/grimoire/`, `ft_kaboom_0.py`, `ft_kaboom_1.py` |

## Usage

Run all commands from the root of the repository.

### Exercise 0

```bash
python3 ex0/construct.py          # outside a virtual environment
python3 -m venv lab_env
source lab_env/bin/activate       # Linux / macOS
python3 ex0/construct.py          # inside the virtual environment
```

Install the reagents with `pip`:

```bash
pip install -r ex0/requirements.txt
python3 ex0/loading.py
```

Or with Poetry:

```bash
cd ex0
poetry install
poetry run python loading.py
```

### Exercise 1

```bash
cp ex1/.env.example ex1/.env      # then edit ex1/.env
python3 ex1/oracle.py
```

Environment variables have priority over the `.env` file:

```bash
MATRIX_MODE=production API_KEY=secret123 python3 ex1/oracle.py
```

Configuration variables used: `MATRIX_MODE`, `DATABASE_URL`, `API_KEY`,
`LOG_LEVEL`, `ZION_ENDPOINT`.

### Exercises 2, 3 and 4

```bash
python3 ft_alembic_0.py
python3 ft_alembic_1.py
python3 ft_distillation_0.py
python3 ft_transmutation_0.py
python3 ft_kaboom_0.py
python3 ft_kaboom_1.py            # this one MUST fail (see below)
```

`ft_kaboom_1.py` is **supposed to fail** with an `ImportError`. It shows
what a circular dependency looks like.

## Coding Standards

- Python 3.10+ only.
- The code must respect the `flake8` standards.
- All code must have type annotations, checked with `mypy`.
- `eval()` and `exec()` are forbidden.
- It is forbidden to modify `sys.path`.
- Each exercise lists its own authorized imports. In exercises 2 to 4, only
  the modules you create are allowed.
- In exercises 2 to 4, functions are simple and return strings.
- Never commit real secrets. `.env` must be listed in `ex1/.gitignore`.

## Checking Your Work

Run the linter on all files:

```bash
flake8 .
```

Run the type checker on all files:

```bash
mypy --strict .
```

## Resources

- [Python tutorial: Modules](https://docs.python.org/3/tutorial/modules.html)
- [Python `venv` module](https://docs.python.org/3/library/venv.html)
- [Python import system](https://docs.python.org/3/reference/import.html)
- [pip documentation](https://pip.pypa.io/)
- [Poetry documentation](https://python-poetry.org/docs/)
- [python-dotenv documentation](https://saurabh-kumar.com/python-dotenv/)
- [The Twelve-Factor App: Config](https://12factor.net/config)
- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [PEP 484 – Type Hints](https://peps.python.org/pep-0484/)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI was used as a learning assistant only, for explanations and examples of
concepts. All code was written, tested, and reviewed by the author, who is
able to explain every line during the evaluation.

## Author

`Matteo` – `mamatter`
