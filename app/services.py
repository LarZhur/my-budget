"""Розрахунки: показники, фільтри й класифікація витрат."""
from app.config import MEDIUM_LIMIT, SMALL_LIMIT


def total_amount(expenses):
    """Загальна сума витрат."""
    return sum(expense["amount"] for expense in expenses)


def average_amount(expenses):
    """Середня сума витрати; 0, якщо витрат немає (захист від ділення на нуль)."""
    if not expenses:
        return 0
    return total_amount(expenses) / len(expenses)


def share_required(expenses):
    """Частка обов'язкових витрат у відсотках; 0, якщо витрат немає."""
    if not expenses:
        return 0
    required_count = sum(1 for expense in expenses if expense["required"])
    return required_count / len(expenses) * 100


def classify_amount(amount):
    """Мітка за сумою: дрібна / середня / велика."""
    if amount <= SMALL_LIMIT:
        return "дрібна"
    elif amount <= MEDIUM_LIMIT:
        return "середня"
    else:
        return "велика"


def filter_expenses(expenses, categories=None, kind="усі"):
    """Повертає витрати вибраних категорій і типу.

    categories — список категорій (None або порожній список означає «усі»);
    kind — «усі», «обов'язкові» або «необов'язкові».
    """
    result = []
    for expense in expenses:
        if categories and expense["category"] not in categories:
            continue
        if kind == "обов'язкові" and not expense["required"]:
            continue
        if kind == "необов'язкові" and expense["required"]:
            continue
        result.append(expense)
    return result


def totals_by_category(expenses):
    """Сума витрат за кожною категорією: {категорія: сума}."""
    totals = {}
    for expense in expenses:
        totals[expense["category"]] = totals.get(expense["category"], 0) + expense["amount"]
    return totals
