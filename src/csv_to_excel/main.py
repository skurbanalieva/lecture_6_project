import argparse
import logging
import sys

# Импортируем наши новые модули
from csv_to_excel.io import read_csv, save_excel
from csv_to_excel.core import process_data
from csv_to_excel.config import load_config

if sys.version_info < (3, 14):
    raise RuntimeError(f"Python 3.14+ required, you have {sys.version}")

logger = logging.getLogger(__name__)


def parse_args():
    """Читает аргументы командной строки."""
    parser = argparse.ArgumentParser(description="CSV → Excel")
    # Теперь аргументы не обязательные (required), так как они могут быть в конфиге
    parser.add_argument("--input", help="путь к CSV-файлу")
    parser.add_argument("--output", help="путь к Excel-файлу")
    parser.add_argument("--config", help="путь к YAML-файлу конфигурации")
    return parser.parse_args()


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S",
    )


def main():
    setup_logging()
    args = parse_args()

    # Загружаем конфиг, если он передан
    config = load_config(args.config) if args.config else {}

    # Берем пути из аргументов CLI, или из конфига, или ставим заглушку
    input_path = args.input or config.get('input_file')
    output_path = args.output or config.get('output_file')

    if not input_path or not output_path:
        logger.error("Не указаны пути к файлам! Передайте --input и --output или используйте --config.")
        sys.exit(1)

    logger.info("Чтение: %s", input_path)
    df = read_csv(input_path)

    logger.info("Обработка данных...")
    df = process_data(df)

    logger.info("Сохранение: %s", output_path)
    save_excel(df, output_path)

    logger.info("Готово: %s", output_path)


if __name__ == "__main__":
    main()