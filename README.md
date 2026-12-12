# Проект: CSV to Excel Converter

## 1. Что делает проект
Конвертирует данные из формата CSV в отформатированный Excel-файл. 
**Что внутри:**
- CLI-интерфейс с поддержкой аргументов (`argparse`).
- Гибкая настройка параметров через YAML-конфиг.
- Логирование всех этапов работы.

## 2. Требования
- Python 3.14+ (проверено на Python 3.14)
- Системные зависимости: отсутствуют (используются только стандартные библиотеки ОС).

## 3. Установка
Склонируйте репозиторий и установите проект в режиме разработки:

git clone <ссылка_на_репозиторий>

cd lecture_6_project

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install -e .

Copy-Item .env.example .env

Copy-Item configs/config.example.yaml configs/config.yaml


