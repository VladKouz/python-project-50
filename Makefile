install:
	uv sync

check:
	uv check

build:
	rm -rf dist
	uv build

test:
	uv run pytest -vv -s tests

test-coverage:
	uv run pytest --cov=gendiff --cov-report term --cov-report xml

help:
	uv run gendiff -h

go1:
	uv run gendiff -f stylish data/json_file_1.json data/json_file_2.json

go2:
	uv run gendiff -f plain data/json_file_1.json data/json_file_2.json

go3:
	uv run gendiff -f json data/json_file_1.json data/json_file_2.json

go4:
	uv run gendiff -f stylish data/yaml_file_1.yaml data/yaml_file_2.yaml

go5:
	uv run gendiff -f plain data/yaml_file_1.yaml data/yaml_file_2.yaml

go6:
	uv run gendiff -f json data/yaml_file_1.yaml data/yaml_file_2.yaml

go7:
	uv run gendiff -f stylish tests/test_data/simple_yaml_1.yaml tests/test_data/simple_yaml_2.yaml
		

go8:

package-install:
	uv tool install --force dist/*.whl

lint:
	uv run ruff check src/gendiff

lint-fix:
	uv run ruff check --fix src/gendiff

uninstall:
	uv tool uninstall gendiff