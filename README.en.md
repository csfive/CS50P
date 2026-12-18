# Harvard CS50P

[中文](./README.md) · English

Personal solutions for Harvard [CS50P](https://cs50.harvard.edu/python/). Notes live at [CS Five](https://csfive.org/cs50p/).

## Progress

| Week | Topic | Pset | Code | Status |
| --- | --- | --- | --- | --- |
| 0 | [Functions, Variables](https://cs50.harvard.edu/python/weeks/0/) | [Pset 0](https://cs50.harvard.edu/python/psets/0/) | [00-functions](./00-functions) | ✅ |
| 1 | [Conditionals](https://cs50.harvard.edu/python/weeks/1/) | [Pset 1](https://cs50.harvard.edu/python/psets/1/) | [01-conditionals](./01-conditionals) | ✅ |
| 2 | [Loops](https://cs50.harvard.edu/python/weeks/2/) | [Pset 2](https://cs50.harvard.edu/python/psets/2/) | [02-loops](./02-loops) | ✅ |
| 3 | [Exceptions](https://cs50.harvard.edu/python/weeks/3/) | [Pset 3](https://cs50.harvard.edu/python/psets/3/) | [03-exceptions](./03-exceptions) | ✅ |
| 4 | [Libraries](https://cs50.harvard.edu/python/weeks/4/) | [Pset 4](https://cs50.harvard.edu/python/psets/4/) | [04-libraries](./04-libraries) | ✅ |
| 5 | [Unit Tests](https://cs50.harvard.edu/python/weeks/5/) | [Pset 5](https://cs50.harvard.edu/python/psets/5/) | [05-unit-tests](./05-unit-tests) | ✅ |
| 6 | [File I/O](https://cs50.harvard.edu/python/weeks/6/) | [Pset 6](https://cs50.harvard.edu/python/psets/6/) | [06-file-io](./06-file-io) | ✅ |
| 7 | [Regular Expressions](https://cs50.harvard.edu/python/weeks/7/) | [Pset 7](https://cs50.harvard.edu/python/psets/7/) | [07-regex](./07-regex) | ✅ |
| 8 | [Object-Oriented Programming](https://cs50.harvard.edu/python/weeks/8/) | [Pset 8](https://cs50.harvard.edu/python/psets/8/) | [08-oop](./08-oop) | ✅ |
| 9 | [Et Cetera](https://cs50.harvard.edu/python/weeks/9/) | — | — | ✅ |
| ✦ | [Final Project](https://cs50.harvard.edu/python/project/) | — | [dashboard](https://github.com/csfive/dashboard/blob/main/scripts/sync_data.py) | ✅ |

## Usage

Local syntax checks, script execution, `pytest` runs, `style50` / `check50` checks, and `submit50` submissions are handled by the root [`Makefile`](./Makefile) with `uv`.

Initial setup after cloning:

```bash
uv sync   # Install Python and dependencies into .venv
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

- [Course Home](https://cs50.harvard.edu/python/) · [Official GitHub](https://github.com/cs50) · [Gradebook](https://cs50.me/cs50p)
- [Python Documentation](https://docs.python.org/3/) · [CS50 Docs](https://cs50.readthedocs.io/)

Course materials by David J. Malan ([CC BY-NC-SA 4.0](https://cs50.harvard.edu/python/license/)). This repository contains personal solutions only.
