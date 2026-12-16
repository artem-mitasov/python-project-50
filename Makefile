install:
	uv sync

gendiff:
	uv run src/gendiff

build:
	uv build

package-install:
	uv tool install dist/*.whl

lint:
	uv run ruff check src/gendiff

lint-fix:
	uv run ruff check --fix src/gendiff

test:
	uv run pytest

test-coverage:
	uv run pytest --cov=gendiff

check:
	uv check