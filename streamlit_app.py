"""Сторінка в браузері для програми «Мої витрати».

Запуск: streamlit run streamlit_app.py
Логіку не переписуємо — імпортуємо з пакета app/ (той самий, що використовує main.py).
"""
import pandas as pd
import streamlit as st

from app.config import DATA_FILE
from app.data_loader import load_expenses, load_expenses_from_bytes
from app.exceptions import InvalidExpenseError
from app.services import (
    average_amount,
    classify_amount,
    filter_expenses,
    share_required,
    total_amount,
    totals_by_category,
)

st.set_page_config(page_title="Мої витрати", page_icon="💰")
st.title("💰 Мої витрати за місяць")
st.info(
    "Оберіть у бічній панелі категорії й тип витрат — показники, таблиця й графік "
    "оновляться автоматично. Можна завантажити власний CSV-файл зі стовпцями "
    "id, date, category, amount, required. Дані у прикладі вигадані."
)

# ---------- Дані: вбудований файл або завантажений користувачкою ----------
uploaded = st.sidebar.file_uploader("Свій CSV-файл (необов'язково)", type="csv")

try:
    if uploaded is not None:
        expenses, warnings = load_expenses_from_bytes(uploaded.getvalue())
        st.caption(f"Дані з файлу: {uploaded.name}")
    else:
        expenses, warnings = load_expenses(DATA_FILE)
        st.caption("Дані: data/expenses.csv (вигаданий приклад за листопад 2026)")
except FileNotFoundError:
    st.error(f"Не знайдено файл даних {DATA_FILE.name}. Перевірте, що він лежить у папці data.")
    st.stop()
except UnicodeDecodeError:
    st.error("Не вдалося прочитати файл: збережіть його в кодуванні UTF-8.")
    st.stop()
except InvalidExpenseError as error:
    st.error(f"Помилка у файлі: {error}")
    st.stop()

if warnings:
    with st.expander(f"⚠️ Пропущено рядків із помилками: {len(warnings)}"):
        for warning in warnings:
            st.write("•", warning)

if not expenses:
    st.error("У файлі немає жодної правильної витрати.")
    st.stop()

# ---------- Фільтри в бічній панелі ----------
st.sidebar.header("Фільтри")
all_categories = sorted({expense["category"] for expense in expenses})
chosen_categories = st.sidebar.multiselect("Категорії", all_categories, default=all_categories)
kind = st.sidebar.radio("Тип витрат", ["усі", "обов'язкові", "необов'язкові"])

selected = filter_expenses(expenses, chosen_categories, kind)

if not selected:
    st.warning("За вибраними фільтрами витрат немає. Змініть категорії або тип витрат.")
    st.stop()

# ---------- Показники ----------
col1, col2, col3, col4 = st.columns(4)
col1.metric("Кількість витрат", len(selected))
col2.metric("Загальна сума", f"{total_amount(selected):.0f} грн")
col3.metric("Середня витрата", f"{average_amount(selected):.1f} грн")
col4.metric("Обов'язкові", f"{share_required(selected):.1f} %")

# ---------- Таблиця й графік ----------
table = pd.DataFrame(selected)
table["label"] = table["amount"].apply(classify_amount)
table = table.rename(columns={
    "id": "№", "date": "Дата", "category": "Категорія",
    "amount": "Сума, грн", "required": "Обов'язкова", "label": "Мітка",
})

tab_table, tab_chart = st.tabs(["Таблиця", "Графік"])
with tab_table:
    st.dataframe(table, hide_index=True, width="stretch")
with tab_chart:
    by_category = pd.Series(totals_by_category(selected), name="Сума, грн").sort_values(ascending=False)
    st.subheader("Сума витрат за категоріями, грн")
    st.bar_chart(by_category)
