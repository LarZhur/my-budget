"""Тести логіки. Запуск з кореня проєкту: python -m pytest -v"""
import pytest

from app.data_loader import parse_expense
from app.exceptions import InvalidExpenseError
from app.services import (
    average_amount,
    classify_amount,
    filter_expenses,
    share_required,
    total_amount,
)

SAMPLE = [
    {"id": 1, "date": "2026-11-02", "category": "продукти", "amount": 850.0, "required": True},
    {"id": 2, "date": "2026-11-03", "category": "кава", "amount": 95.0, "required": False},
    {"id": 3, "date": "2026-11-10", "category": "комуналка", "amount": 1800.0, "required": True},
    {"id": 4, "date": "2026-11-18", "category": "кава", "amount": 55.0, "required": False},
]


def test_total_and_average():
    assert total_amount(SAMPLE) == 2800       # 850 + 95 + 1800 + 55, порахувала вручну
    assert average_amount(SAMPLE) == 700      # 2800 / 4


def test_average_of_empty_list_is_zero():
    assert average_amount([]) == 0            # без ZeroDivisionError


def test_share_required():
    assert share_required(SAMPLE) == 50       # 2 обов'язкові з 4


def test_classify_amount_limits():
    assert classify_amount(200) == "дрібна"   # межа включно
    assert classify_amount(1000) == "середня"
    assert classify_amount(1001) == "велика"


def test_filter_by_category_and_kind():
    coffee = filter_expenses(SAMPLE, ["кава"], "усі")
    assert [expense["id"] for expense in coffee] == [2, 4]
    required = filter_expenses(SAMPLE, None, "обов'язкові")
    assert [expense["id"] for expense in required] == [1, 3]


def test_parse_expense_rejects_text_amount():
    row = {"id": "12", "date": "2026-11-29", "category": "продукти", "amount": "сто", "required": "True"}
    with pytest.raises(InvalidExpenseError):
        parse_expense(row)


def test_parse_expense_rejects_negative_amount():
    row = {"id": "13", "date": "2026-11-30", "category": "таксі", "amount": "-150", "required": "False"}
    with pytest.raises(InvalidExpenseError):
        parse_expense(row)
