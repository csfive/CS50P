# Harvard CS50P

中文 · [English](./README.en.md)

哈佛 [CS50P](https://cs50.harvard.edu/python/) 个人作业代码，配套笔记见 [CS Five](https://csfive.org/cs50p/)。

## 进度

| 周 | 主题 | 作业 | 代码 | 状态 |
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

## 本地运行

通过根目录 [`Makefile`](./Makefile) 与 `uv` 统一管理 Python 环境、单元测试（`pytest`）、代码检查与题目提交。

首次拉取后准备环境：

```bash
uv sync   # 安装 Python 与依赖到 .venv
```

如需本地跑 `check50` / `style50` / `submit50`，额外安装全局 CLI：

```bash
uv tool install check50 --with pip
uv tool install style50
uv tool install submit50
```

常用命令（直接运行 `make` 查看帮助）：

```bash
make r <name> [args...]   # 运行题目脚本（例：make r indoor、make r bitcoin 2）
make t <name>             # 运行 pytest 单元测试（例：make t test_bank）
make s <name>             # 运行 style50 风格检查
make c <name>             # 离线运行 check50（Week 5 自动映射 tests/<name>）
make c <name> UPDATE=1    # 联网刷新用例库后运行
make c <name> REMOTE=1    # 上传云端运行
make sub <name>           # 提交到 CS50（submit50）
make clean                # 清理 __pycache__ 与 .pytest_cache
```

## 资源

- [课程主页](https://cs50.harvard.edu/python/) · [官方 GitHub](https://github.com/cs50) · [Gradebook](https://cs50.me/cs50p)
- [Python 官方文档](https://docs.python.org/3/) · [CS50 Docs](https://cs50.readthedocs.io/)

课程材料由 David J. Malan 讲授，遵循 [CC BY-NC-SA 4.0](https://cs50.harvard.edu/python/license/)，本仓库仅含个人作业代码。
