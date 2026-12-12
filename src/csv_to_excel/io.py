import pandas as pd
import os

def read_csv(path):
    """Читает CSV-файл и возвращает DataFrame."""
    return pd.read_csv(path)

def save_excel(df, path):
    """Сохраняет DataFrame в Excel-файл."""
    # Создаем папку, если ее нет
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_excel(path, index=False)