import pandas as pd


def validate_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Очищает данные от ошибок датчиков и фильтрует по физическим диапазонам.

    Логика фильтрации:
    - Удаляет записи, где значения равны -999 (код ошибки датчика).
    - Оставляет только значения в допустимых технических пределах:
      * Давление: 200–300 бар
      * Температура: 60–70 °C
      * Дебит: 100–150 м³/сут

    Args:
        df (pd.DataFrame): Исходный DataFrame с "сырыми" данными.

    Returns:
        pd.DataFrame: Очищенный DataFrame, содержащий только валидные записи.
    """

    df_clean = df.copy()

    # Убираем коды ошибок (-999)
    df_clean = df_clean[df_clean['pressure'] != -999]
    df_clean = df_clean[df_clean['temperature'] != -999]
    df_clean = df_clean[df_clean['flow_rate'] != -999]

    # Фильтруем по допустимым диапазонам
    df_clean = df_clean[
        (df_clean['pressure'] >= 200) & (df_clean['pressure'] <= 300)
        ]
    df_clean = df_clean[
        (df_clean['temperature'] >= 60) & (df_clean['temperature'] <= 70)
        ]
    df_clean = df_clean[
        (df_clean['flow_rate'] >= 100) & (df_clean['flow_rate'] <= 150)
        ]

    return df_clean