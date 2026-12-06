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

## Установка

<!-- Опишите установку: клонирование, зависимости, переменные окружения -->

```bash
git clone https://github.com/VladKouz/python-project-50.git
cd python-project-50
```

```bash
make install
make build
make package-install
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
Файлы `file3.json`, `file4.json`, `file3.yaml`, `file4.yaml` находятся в папке
`data` внутри проекта. Выполняйте команды из корня репозитория:
```bash
gendiff -h
gendiff data/file1.json data/file2.json
gendiff -f json data/file3.json data/file4.json
gendiff -f yaml data/file3.yaml data/file4.yaml
```
###  Вывод справки и результатов для json и yaml (asciinema)
[![asciicast](https://asciinema.org/a/gN6UydAKjGWZPIMR.svg)](https://asciinema.org/a/gN6UydAKjGWZPIMR)

---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.
