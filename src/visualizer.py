import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path

# Настройка стилей
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 10


def plot_pressure_trends(df: pd.DataFrame, output_dir: str = 'output/plots'):
    """
    Строит линейный график динамики давления по дням для каждой скважины.

    Args:
        df (pd.DataFrame): DataFrame с данными (должен содержать 'date', 'pressure', 'well_id').
        output_dir (str): Директория для сохранения изображения.
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(12, 6))
    for well_id in df['well_id'].unique():
        well_data = df[df['well_id'] == well_id]
        plt.plot(well_data['date'], well_data['pressure'],
                 marker='o', label=f'{well_id}', linewidth=2)

    plt.title('Динамика давления по скважинам', fontsize=14, fontweight='bold')
    plt.xlabel('Дата')
    plt.ylabel('Давление, бар')
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()

    output_path = f'{output_dir}/pressure_trends.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"   ✓ График сохранён: {output_path}")
    plt.close()


def plot_temp_vs_flow(df: pd.DataFrame, output_dir: str = 'output/plots'):
    """
    Строит диаграмму рассеяния (Scatter Plot): Температура \ Дебит.

    Args:
        df (pd.DataFrame): DataFrame с данными.
        output_dir (str): Директория для сохранения изображения.
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(8, 6))
    sns.scatterplot(data=df, x='temperature', y='flow_rate',
                    hue='well_id', s=100, alpha=0.8)

    plt.title('Температура vs Дебит', fontsize=14, fontweight='bold')
    plt.xlabel('Температура, °C')
    plt.ylabel('Дебит, м³/сут')
    plt.tight_layout()

    output_path = f'{output_dir}/temp_vs_flow.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"   ✓ График сохранён: {output_path}")
    plt.close()


def plot_avg_values(stats: pd.DataFrame, output_dir: str = 'output/plots'):
    """
    Строит столбчатую диаграмму (Bar Chart) средних значений давления по скважинам.

    Args:
        stats (pd.DataFrame): DataFrame со статистикой (результат calculate_statistics).
        output_dir (str): Директория для сохранения изображения.
    """

    Path(output_dir).mkdir(parents=True, exist_ok=True)

    # Подготовка данных для графика
    plot_data = stats['pressure']['mean'].reset_index()
    plot_data.columns = ['well_id', 'avg_pressure']

    plt.figure(figsize=(8, 6))
    bars = plt.bar(plot_data['well_id'], plot_data['avg_pressure'],
                   color=['#2E86AB', '#A23B72'], edgecolor='black')

    # Добавляем значения на столбцы
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2., height,
                 f'{height:.1f}', ha='center', va='bottom', fontsize=11)

    plt.title('Среднее давление по скважинам', fontsize=14, fontweight='bold')
    plt.ylabel('Давление, бар')
    plt.xlabel('Скважина')
    plt.tight_layout()

    output_path = f'{output_dir}/avg_pressure.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"   ✓ График сохранён: {output_path}")
    plt.close()


def show_plot_interactive(df: pd.DataFrame, column: str = 'pressure'):
    """
    Показывает график в отдельном окне (для отладки).
    """
    plt.figure(figsize=(10, 5))
    for well_id in df['well_id'].unique():
        well_data = df[df['well_id'] == well_id]
        plt.plot(well_data['date'], well_data[column],
                 marker='o', label=f'{well_id}')

    plt.title(f'{column} по времени')
    plt.xlabel('Дата')
    plt.ylabel(column)
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()  # Откроет окно с графиком