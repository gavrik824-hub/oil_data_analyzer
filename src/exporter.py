import pandas as pd
import sqlite3
from pathlib import Path


def export_to_sqlite(df: pd.DataFrame, db_path: str):
    """
    Сохраняет очищенные данные в SQLite базу данных.

    Args:
        df (pd.DataFrame): DataFrame с очищенными данными.
        db_path (str): Путь к файлу базы данных (например, 'database/production.db').
    """

    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    df.to_sql('production_data', conn, if_exists='replace', index=False)
    conn.close()

def export_statistics(stats: pd.DataFrame, output_path: str):
    """
    Сохраняет сводную статистику в CSV файл.

    Args:
        stats (pd.DataFrame): DataFrame со статистикой.
        output_path (str): Путь для сохранения CSV файла.
    """

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    stats.to_csv(output_path)


def export_to_excel(stats: pd.DataFrame, output_path: str):
    """
    Экспортирует статистику в Excel с форматированием и единицами измерения.

    Функция добавляет единицы измерения к заголовкам (бар, °C, м³/сут),
    делает заголовки жирным шрифтом и автоматически подбирает ширину столбцов.

    Args:
        stats (pd.DataFrame): DataFrame со статистикой (MultiIndex columns).
        output_path (str): Путь для сохранения Excel файла (.xlsx).

    Note:
        Требует установленной библиотеки openpyxl.
    """

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    # Копируем и переименовываем столбцы
    stats_formatted = stats.copy()
    new_columns = []

    for col in stats_formatted.columns:
        param = col[0]
        metric = col[1]

        if param == 'pressure':
            unit = ' (бар)'
        elif param == 'temperature':
            unit = ' (°C)'
        elif param == 'flow_rate':
            unit = ' (м³/сут)'
        else:
            unit = ''

        new_columns.append((f'{param}{unit}', metric))

    stats_formatted.columns = pd.MultiIndex.from_tuples(new_columns)

    # Экспорт
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        stats_formatted.to_excel(writer, sheet_name='Статистика')
        worksheet = writer.sheets['Статистика']

        # 1. Делаем заголовки жирными
        for row in worksheet.iter_rows(min_row=1, max_row=2):
            for cell in row:
                cell.font = cell.font.copy(bold=True)

        # 2. Автоширина (исправленная версия)
        for column in worksheet.columns:
            # Ищем ячейку, у которой есть column_letter (пропускаем объединенные)
            valid_cell = None
            for cell in column:
                if hasattr(cell, 'column_letter'):
                    valid_cell = cell
                    break

            if valid_cell:
                max_length = 0
                for cell in column:
                    try:
                        if cell.value is not None:
                            length = len(str(cell.value))
                            if length > max_length:
                                max_length = length
                    except:
                        pass

                worksheet.column_dimensions[valid_cell.column_letter].width = max_length + 4