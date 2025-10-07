ifeq (test,$(firstword $(MAKECMDGOALS)))
  # Use the rest as arguments for 'test'
  TEST_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  # Turn them into do-nothing targets to prevent errors
  $(eval $(TEST_ARGS):;@:)
endif

ifeq (lint,$(firstword $(MAKECMDGOALS)))
  # Use the rest as arguments for 'lint'
  LINT_ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))
  # Turn them into do-nothing targets to prevent errors
  $(eval $(LINT_ARGS):;@:)
endif

# Determine which compose command to use
COMPOSE_CMD := $(shell if command -v docker-compose >/dev/null 2>&1; then echo "docker-compose"; elif command -v docker >/dev/null 2>&1 && docker compose version >/dev/null 2>&1; then echo "docker compose"; else echo ""; fi)

# Check if the compose command is available
check-docker:
    @if [ -z "$(COMPOSE_CMD)" ]; then \
       echo "Error: Neither docker-compose nor docker compose is available."; \
       exit 1; \
    fi


# Commands
run: check-docker
    $(COMPOSE_CMD) -f docker-compose.yml up -d --force-recreate

migrate: check-docker
    $(COMPOSE_CMD) -f docker-compose.yml exec app python3 manage.py migrate

stop: check-docker
    $(COMPOSE_CMD) -f docker-compose.yml stop

lint:
    uv run ruff check $(LINT_ARGS)

format:
    uv run ruff format . --diff

test: check-docker
    $(COMPOSE_CMD) -f docker-compose.yaml exec app pytest $(TEST_ARGS)