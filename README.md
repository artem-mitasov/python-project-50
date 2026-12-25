# Вычислитель отличий (Python)

[![hexlet-check](https://github.com/artem-mitasov/python-project-50/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/artem-mitasov/python-project-50/actions)

[![Python CI](https://github.com/artem-mitasov/python-project-50/actions/workflows/pyci.yml/badge.svg)](https://github.com/artem-mitasov/python-project-50/actions/workflows/pyci.yml)

CLI-утилита для сравнения двух конфигурационных файлов. Поддерживает форматы JSON и YAML и позволяет выводить различия в нескольких форматах: `stylish`, `plain` и `json`.

В проекте отрабатывается работа с коллекциями, построение и обход деревьев, парсинг и обработка разных форматов данных. Также рассматриваются автоматическое тестирование с `pytest`, непрерывная интеграция (CI) и элементы экстремального программирования (XP).

Учебный проект [Хекслета](https://ru.hexlet.io/programs/python).

Демонстрация работы: [asciinema]( https://asciinema.org/a/pVdNJ9YOLPldb1Vl).

## Стек

- Python
- uv
- argparse
- pathlib
- json
- PyYAML
- pytest
- Ruff
- JSON
- YAML

## Установка

Клонируйте репозиторий:

```bash
git clone https://github.com/artem-mitasov/python-project-50.git
cd python-project-50
```

Установите зависимости:

```bash
make install
```

Соберите пакет:

```bash
make build
```

Установите CLI-утилиту:

```bash
make package-install
```

## Использование

Общий формат команды:

```bash
gendiff [options] <first_file> <second_file>
```

Сравнение JSON-файлов:

```bash
gendiff examples/file1.json examples/file2.json
```

Сравнение YAML-файлов:

```bash
gendiff examples/file1.yml examples/file2.yml
```

По умолчанию результат выводится в формате `stylish`.

Чтобы выбрать формат вывода, используйте опцию `-f` или `--format`:

```bash
gendiff -f stylish examples/file1.json examples/file2.json
gendiff -f plain examples/file1.json examples/file2.json
gendiff -f json examples/file1.json examples/file2.json
```

Справка по команде:

```bash
gendiff --help
```

## Разработка

Запуск тестов:

```bash
make test
```

Проверка покрытия тестами:

```bash
make test-coverage
```

Проверка кода линтером:

```bash
make lint
```

Автоматические тесты Хекслета запускаются при каждом коммите. За их запуск отвечает workflow `.github/workflows/hexlet-check.yml`. Не удаляйте и не переименовывайте этот файл или репозиторий.

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.
