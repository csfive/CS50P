export PATH := $(CURDIR)/.venv/bin:$(PATH)

YEAR ?= 2022

ACTIONS := b r t s c sub build run test style check submit
ifeq ($(filter $(firstword $(MAKECMDGOALS)),$(ACTIONS)),$(firstword $(MAKECMDGOALS)))
  NAME := $(word 2,$(MAKECMDGOALS))
  ifneq ($(NAME),)
    $(eval .PHONY: $(NAME))
    $(eval $(NAME):;@:)
  endif
  ifeq ($(filter $(firstword $(MAKECMDGOALS)),r run),$(firstword $(MAKECMDGOALS)))
    RUN_ARGS := $(wordlist 3,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
    $(foreach a,$(filter-out $(ACTIONS) $(NAME) help clean,$(sort $(RUN_ARGS))),$(eval .PHONY: $(a))$(eval $(a):;@:))
  endif
endif

DIR         := $(firstword $(wildcard $(NAME) $(if $(findstring /,$(NAME)),0$(subst /,-*/,$(NAME))) 0*-*/$(NAME)))
PY_SRCS     := $(wildcard $(DIR)/*.py)
TEST_SRCS   := $(wildcard $(DIR)/test_*.py)
NON_TEST_PY := $(filter-out $(DIR)/test_%,$(PY_SRCS))
BASE_NAME   := $(notdir $(patsubst %/,%,$(or $(DIR),$(NAME))))
MAIN_PY     := $(or $(firstword $(filter $(DIR)/$(BASE_NAME).py,$(NON_TEST_PY))),$(firstword $(NON_TEST_PY)))
SLUG        := $(if $(S),$(S),$(if $(findstring 05-unit-tests/,$(DIR)),$(subst test_,tests/,$(BASE_NAME)),$(BASE_NAME)))
CHECK_MODE   = $(if $(REMOTE),,$(if $(UPDATE),--local,--offline))

.DEFAULT_GOAL := help
.PHONY: help b build r run t test s style c check sub submit clean

help:
	@echo "Usage:"
	@echo "  make r <name> [args...]   语法检查并运行（例：make r indoor；传参如 make r bitcoin 2）"
	@echo "  make t <name>             运行 pytest 单元测试"
	@echo "  make s <name>             运行 style50 风格检查"
	@echo "  make c <name>             离线运行 check50（Week 5 自动映射 tests/<name>）"
	@echo "  make c <name> UPDATE=1    联网刷新用例库后运行"
	@echo "  make c <name> REMOTE=1    上传云端运行"
	@echo "  make sub <name>           提交到 CS50（submit50）"
	@echo "  make clean                清理 __pycache__ 与 .pytest_cache"

b:
	@test -n "$(NAME)" || { echo "Usage: make r <name> (e.g. make r indoor)"; exit 1; }
	@test -n "$(DIR)" || { echo "Error: '$(NAME)' not found under $(NAME)/ or 0*-*/$(NAME)/"; exit 1; }
	@test -n "$(PY_SRCS)" || { echo "Error: no .py files found in $(DIR)"; exit 1; }
	@python3 -c "import ast, sys; [ast.parse(open(f).read(), f) for f in sys.argv[1:]]" $(PY_SRCS)

build: b

r: b
	@test -n "$(MAIN_PY)" || { echo "Error: no runnable entrypoint found in $(DIR) (try make t $(NAME))"; exit 1; }
	cd $(DIR) && python3 $(notdir $(MAIN_PY))$(if $(RUN_ARGS), $(RUN_ARGS))$(if $(ARGS), $(ARGS))

run: r

t:
	@test -n "$(NAME)" || { echo "Usage: make t <name> (e.g. make t test_bank)"; exit 1; }
	@test -n "$(DIR)" || { echo "Error: '$(NAME)' not found under $(NAME)/ or 0*-*/$(NAME)/"; exit 1; }
	@test -n "$(TEST_SRCS)" || { echo "Error: no test_*.py files found in $(DIR)"; exit 1; }
	cd $(DIR) && pytest

test: t

s:
	@test -n "$(NAME)" || { echo "Usage: make s <name> (e.g. make s indoor)"; exit 1; }
	@test -n "$(DIR)" || { echo "Error: '$(NAME)' not found under $(NAME)/ or 0*-*/$(NAME)/"; exit 1; }
	style50 $(PY_SRCS)

style: s

c:
	@test -n "$(NAME)" || { echo "Usage: make c <name> (e.g. make c indoor)"; exit 1; }
	@test -n "$(DIR)" || { echo "Error: '$(NAME)' not found under $(NAME)/ or 0*-*/$(NAME)/"; exit 1; }
	cd $(DIR) && check50 $(CHECK_MODE) cs50/problems/$(YEAR)/python/$(SLUG)

check: c

sub:
	@test -n "$(NAME)" || { echo "Usage: make sub <name> (e.g. make sub indoor)"; exit 1; }
	@test -n "$(DIR)" || { echo "Error: '$(NAME)' not found under $(NAME)/ or 0*-*/$(NAME)/"; exit 1; }
	cd $(DIR) && submit50 cs50/problems/$(YEAR)/python/$(SLUG)

submit: sub

clean:
	@find . -maxdepth 4 -type d \( -name '__pycache__' -o -name '.pytest_cache' \) -exec rm -rf {} +
	@find . -maxdepth 4 -name '*.pyc' -delete
