# Вычислитель отличий (Python)

[![hexlet-check](https://github.com/VladKouz/python-project-50/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/VladKouz/python-project-50/actions) [![pyci](https://github.com/VladKouz/python-project-50/actions/workflows/pyci.yml/badge.svg)](https://github.com/VladKouz/python-project-50/actions)


## Учебный проект Вычислитель отличий в рамках обучения разработке Python на платформе Хекслет https://ru.hexlet.io/

## Описание проекта

«Вычислитель отличий» — программа, которая определяет разницу между двумя структурами данных. Это популярная задача, для которой существуют онлайн-сервисы вроде jsondiff.

Возможности утилиты:

Поддержка разных входных форматов: YAML, JSON
Генерация отчёта в форматах plain text, stylish и JSON

Учебный проект Хекслета: https://ru.hexlet.io/programs/python
Как это должно работать: https://asciinema.org/a/Pe6QypnLEmFWssNAjCOJN1iii

## Стек

- Python

## Установка и удаление
<!-- Опишите установку: клонирование, зависимости, переменные окружения -->
Предполагается, что у пользователя установлен менеджер пакетов uv. 
Проверить:
```bash
uv --version
```

Если нет, то нужно установить
macOS / Linux:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
Windows (PowerShell):
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Сначала клонируем репозиторий
```bash
git clone https://github.com/VladKouz/python-project-50.git
cd python-project-50
```

Потом устанавливаем зависимости и пакет
```bash
make install #uv sync
make build #uv build
make package-install #uv tool install --force dist/*.whl
```

Удаление установленного пакета:
```bash
make uninstall #uv tool uninstall gendiff
```

## Использование
```bash
gendiff [-h] [-f FORMAT] first_file second_file

positional arguments:
  first_file            First configuration file
  second_file           Second configuration file

options:
  -h, --help            show this help message and exit
  -f, --format FORMAT   set format of output
```
<!-- Добавьте примеры запуска и запись asciinema — именно это смотрит работодатель -->

### Пример работы::
Файлы `json_file_1.json`, `json_file_2.json`, `yaml_file_1.yaml`, `yaml_file_2.yaml` находятся в папке
`data` внутри проекта. Выполняйте команды из корня репозитория:
```bash
gendiff -h
gendiff data/json_file_1.json data/json_file_2.json
gendiff -f stylish data/json_file_1.json data/json_file_2.json
gendiff -f plain data/yaml_file_1.yaml data/yaml_file_2.yaml
```
При ошибке входных данных утилита выводит сообщение в stderr и завершается с ненулевым кодом.

Для удобства добавлены 6 вариантов быстрого запуска:
```bash
make go1 # uv run gendiff -f stylish data/json_file_1.json data/json_file_2.json
make go2 # uv run gendiff -f plain data/json_file_1.json data/json_file_2.json
make go3 # uv run gendiff -f json data/json_file_1.json data/json_file_2.json
make go4 # uv run gendiff -f stylish data/yaml_file_1.yaml data/yaml_file_2.yaml
make go5 # uv run gendiff -f plain data/yaml_file_1.yaml data/yaml_file_2.yaml
make go6 # uv run gendiff -f json data/yaml_file_1.yaml data/yaml_file_2.yaml
```

###  Вывод справки (asciinema)
[![asciicast](https://asciinema.org/a/xQcBsY15nIFq6R4R.svg)](https://asciinema.org/a/xQcBsY15nIFq6R4R)

###  Сравнение json и yaml и вывод в формате stylish (asciinema)
[![asciicast](https://asciinema.org/a/CrFz1Hr6Yv4GgvJ8.svg)](https://asciinema.org/a/CrFz1Hr6Yv4GgvJ8)

###  Сравнение json и yaml и вывод в формате plain (asciinema)
[![asciicast](https://asciinema.org/a/bfVAehQOaoYwz5HM.svg)](https://asciinema.org/a/bfVAehQOaoYwz5HM)

###  Сравнение json и yaml и вывод в формате json (asciinema)
[![asciicast](https://asciinema.org/a/KTUbRK5eizXqO46R.svg)](https://asciinema.org/a/KTUbRK5eizXqO46R)


---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.
