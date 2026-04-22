import pandas as pd

def load_production_data(file_path: str) -> pd.DataFrame:
    """
    Загружает данные о добыче из CSV файла и преобразует даты.

    Args:
        file_path (str): Путь к CSV файлу с исходными данными.

    Returns:
        pd.DataFrame: Таблица с данными, где колонка 'date' приведена к типу datetime.

    Raises:
        FileNotFoundError: Если файл по указанному пути не найден.
        ValueError: Если формат даты в файле некорректен.
    """
    df = pd.read_csv(file_path)
    df['date'] = pd.to_datetime(df['date'])
    return df