install:
	uv sync

build:
	uv build

go:
	uv run gendiff file1 file2

help:
	uv run gendiff -h --dev

package-install:
	uv tool install dist/*.whl

lint:
	uv run ruff check src/gendiff

lint-fix:
	uv run ruff check --fix src/gendiff

reinstall:
	uv tool install --force dist/*.whl

uninstall:
	uv tool uninstall --all