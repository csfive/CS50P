# Harvard CS50P

[中文](./README.md) · English

Personal solutions for Harvard [CS50P](https://cs50.harvard.edu/python/) (CS50's Introduction to Programming with Python). Notes live at [CS Five](https://csfive.netlify.app/cs50p/).

My 2022 attempt is archived on the [`2022`](https://github.com/csfive/CS50P/tree/2022) branch.

## Progress

| Week | Topic | Pset | Code | Status |
| --- | --- | --- | --- | --- |
| 0 | [Functions, Variables](https://cs50.harvard.edu/python/weeks/0/) | [Pset 0](https://cs50.harvard.edu/python/psets/0/) | — | ⬜ |
| 1 | [Conditionals](https://cs50.harvard.edu/python/weeks/1/) | [Pset 1](https://cs50.harvard.edu/python/psets/1/) | — | ⬜ |
| 2 | [Loops](https://cs50.harvard.edu/python/weeks/2/) | [Pset 2](https://cs50.harvard.edu/python/psets/2/) | — | ⬜ |
| 3 | [Exceptions](https://cs50.harvard.edu/python/weeks/3/) | [Pset 3](https://cs50.harvard.edu/python/psets/3/) | — | ⬜ |
| 4 | [Libraries](https://cs50.harvard.edu/python/weeks/4/) | [Pset 4](https://cs50.harvard.edu/python/psets/4/) | — | ⬜ |
| 5 | [Unit Tests](https://cs50.harvard.edu/python/weeks/5/) | [Pset 5](https://cs50.harvard.edu/python/psets/5/) | — | ⬜ |
| 6 | [File I/O](https://cs50.harvard.edu/python/weeks/6/) | [Pset 6](https://cs50.harvard.edu/python/psets/6/) | — | ⬜ |
| 7 | [Regular Expressions](https://cs50.harvard.edu/python/weeks/7/) | [Pset 7](https://cs50.harvard.edu/python/psets/7/) | — | ⬜ |
| 8 | [Object-Oriented Programming](https://cs50.harvard.edu/python/weeks/8/) | [Pset 8](https://cs50.harvard.edu/python/psets/8/) | — | ⬜ |
| 9 | [Et Cetera](https://cs50.harvard.edu/python/weeks/9/) | — | — | ⬜ |
| ✦ | [Final Project](https://cs50.harvard.edu/python/project/) | — | — | ⬜ |

## Usage

Local syntax checks, script execution, `pytest` runs, `style50` / `check50` checks, and `submit50` submissions are handled by the root [`Makefile`](./Makefile) with `uv`.

Initial setup after cloning:

```bash
uv sync                # Install Python 3.15.2 and dependencies into .venv from .python-version + pyproject.toml + uv.lock
```

Optional global CLI tools for `check50`, `style50`, and `submit50`:

```bash
uv tool install check50 --with pip
uv tool install style50
uv tool install submit50
```

Common commands (run `make` for help):

```bash
make r <name> [args...]   # Run a script (e.g. make r indoor, make r bitcoin 2)
make t <name>             # Run pytest unit tests (e.g. make t test_bank)
make s <name>             # Run style50 style check
make c <name>             # Run check50 offline (Week 5 maps to tests/<name> automatically)
make c <name> UPDATE=1    # Refresh checks online and run locally
make c <name> REMOTE=1    # Run remotely on CS50
make sub <name>           # Submit to CS50 (submit50)
make clean                # Remove __pycache__ and .pytest_cache
```

## Resources

- [Course Home](https://cs50.harvard.edu/python/) · [Official GitHub](https://github.com/cs50)
- [Python Documentation](https://docs.python.org/3/) · [CS50 Docs](https://cs50.readthedocs.io/)

Course materials by David J. Malan ([CC BY-NC-SA 4.0](https://cs50.harvard.edu/python/license/)). This repository contains personal solutions only.
