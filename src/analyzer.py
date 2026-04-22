import pandas as pd

def calculate_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """
    Рассчитывает сводную статистику по каждой скважине.

    Группирует данные по ID скважины и вычисляет:
    - mean, min, max, std (среднее квадратическое отклонение) для давления
    - mean, min, max для температуры
    - mean, min, max, sum (суммарная добыча) для дебита

    Args:
        df (pd.DataFrame): Очищенный DataFrame с данными.

    Returns:
        pd.DataFrame: DataFrame с многоуровневыми колонками (параметр -> метрика).
    """

    return df.groupby('well_id').agg({
        'pressure': ['mean', 'min', 'max', 'std'],
        'temperature': ['mean', 'min', 'max'],
        'flow_rate': ['mean', 'min', 'max', 'sum']
    }).round(2)

def detect_anomalies(df: pd.DataFrame, column: str, threshold: float = 2.0) -> pd.DataFrame:
    """
    Выявляет аномальные значения методом стандартных отклонений (Z-score).

    Аномалией считается значение, отклоняющееся от среднего более чем на
    threshold * std (по умолчанию 2 сигмы, что покрывает ~95% нормального распределения).

    Args:
        df (pd.DataFrame): DataFrame для анализа.
        column (str): Имя колонки, в которой ищем аномалии.
        threshold (float): Множитель стандартного отклонения (порог чувствительности).

    Returns:
        pd.DataFrame: Исходный DataFrame с добавленной булевой колонкой '{column}_is_anomaly'.
    """
    mean = df[column].mean()
    std = df[column].std()
    df_out = df.copy()
    df_out[f'{column}_is_anomaly'] = (abs(df_out[column] - mean) > threshold * std)
    return df_out