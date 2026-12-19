"""Вивід звіту на екран."""
from app.services import average_amount, classify_amount, share_required, total_amount


def print_report(expenses):
    """Друкує показники і список витрат із мітками."""
    print(f"Кількість витрат: {len(expenses)}")
    print(f"Загальна сума: {total_amount(expenses):.0f} грн")
    print(f"Середня витрата: {average_amount(expenses):.1f} грн")
    print(f"Частка обов'язкових: {share_required(expenses):.1f} %")
    print()
    for expense in expenses:
        label = classify_amount(expense["amount"])
        print(f"{expense['date']}  {expense['category']:<10} {expense['amount']:>7.0f} грн  {label}")
