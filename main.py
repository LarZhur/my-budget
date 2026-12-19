"""Точка входу для терміналу: python main.py"""
from app.config import DATA_FILE
from app.data_loader import load_expenses
from app.exceptions import InvalidExpenseError
from app.report import print_report


def main():
    print("=== Мої витрати за листопад 2026 ===")
    try:
        expenses, warnings = load_expenses(DATA_FILE)
    except FileNotFoundError:
        print(f"Помилка: не знайдено файл даних {DATA_FILE}")
        print("Перевірте, що файл expenses.csv лежить у папці data.")
        return
    except InvalidExpenseError as error:
        print(f"Помилка у файлі даних: {error}")
        return

    for warning in warnings:
        print("Попередження:", warning)
    if warnings:
        print()

    if not expenses:
        print("Немає жодної правильної витрати — звіт не побудовано.")
        return

    print_report(expenses)


if __name__ == "__main__":
    main()
