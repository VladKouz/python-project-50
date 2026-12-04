install:
	uv sync

check:
	uv check

build:
	uv build

test:
	uv run pytest -vv -s src/gendiff/modules/tests

test-coverage:
	uv run pytest --cov=gendiff --cov-report term --cov-report xml

help:
	uv run gendiff -h

go1:
	uv run gendiff -f json data/file3.json data/file4.json

go2:
	uv run gendiff -f yaml data/file3.yaml data/file4.yaml

go3:
	uv run gendiff -f text data/file3.json data/file4.json

go4:
	uv run gendiff -f json data/file1.json data/file2.json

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