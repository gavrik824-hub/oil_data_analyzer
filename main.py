"""
Модуль запуска анализатора производственных данных.

Этот скрипт orchestrates (координирует) весь процесс обработки данных:
от загрузки и валидации до анализа, визуализации и экспорта результатов.

Запуск:
    python main.py
"""

from src.data_loader import load_production_data
from src.data_validator import validate_data
from src.analyzer import calculate_statistics, detect_anomalies
from src.exporter import export_to_sqlite, export_statistics, export_to_excel


def main():
    """
    Основная функция выполнения программы.
    """

    print("🛢️  Запуск анализатора производственных данных...\n")

    # 1. Загрузка
    print("📥 Загрузка данных из CSV...")
    df = load_production_data('data/raw_production_data.csv')
    print(f"   Загружено записей: {len(df)}")

    # 2. Валидация
    print("\n🔍 Валидация данных...")
    df_clean = validate_data(df)
    print(f"   Удалено аномалий: {len(df) - len(df_clean)}")
    print(f"   Осталось записей: {len(df_clean)}")

    # 3. Анализ
    print("\n📊 Расчёт статистики...")
    stats = calculate_statistics(df_clean)
    print(stats)

    # 4. Аномалии
    print("\n⚠️  Поиск аномалий давления...")
    df_anomalies = detect_anomalies(df_clean, 'pressure')
    print(f"   Найдено аномалий: {df_anomalies['pressure_is_anomaly'].sum()}")

    # 5. Экспорт
    print("\n💾 Экспорт результатов...")
    export_to_sqlite(df_clean, 'database/production.db')
    export_statistics(stats, 'output/statistics_report.csv')
    print("   ✅ Готово! Данные сохранены в database/ и output/")

    # 6. Экспорт в Excel (красивый отчёт)
    print("📊 Создание Excel-отчёта...")
    export_to_excel(stats, 'output/statistics_report.xlsx')

    # 7. Визуализация 🎨
    print("\n🎨 Построение графиков...")
    from src.visualizer import plot_pressure_trends, plot_temp_vs_flow, plot_avg_values

    plot_pressure_trends(df_clean)
    plot_temp_vs_flow(df_clean)
    plot_avg_values(stats)
    print("   ✅ Графики сохранены в output/plots/")


if __name__ == '__main__':
    main()