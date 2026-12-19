"""Читання витрат із CSV-файлу або з тексту (наприклад, із завантаженого у Streamlit файлу)."""
import csv
import io

from app.exceptions import InvalidExpenseError

REQUIRED_COLUMNS = ["id", "date", "category", "amount", "required"]


def check_columns(columns):
    """Перевіряє, що у файлі є всі потрібні стовпці; інакше піднімає InvalidExpenseError."""
    missing = [name for name in REQUIRED_COLUMNS if name not in (columns or [])]
    if missing:
        raise InvalidExpenseError(f"у файлі немає стовпців: {', '.join(missing)}")


def parse_expense(row):
    """Перетворює один рядок CSV на словник витрати.

    Піднімає InvalidExpenseError, якщо сума порожня, не число або не додатна.
    """
    expense_id = row["id"]
    amount_text = row["amount"].strip()

    if amount_text == "":
        raise InvalidExpenseError(f"рядок id={expense_id}: порожня сума")

    try:
        amount = float(amount_text)
    except ValueError:
        raise InvalidExpenseError(f"рядок id={expense_id}: сума '{amount_text}' не є числом") from None

    if amount <= 0:
        raise InvalidExpenseError(f"рядок id={expense_id}: сума {amount_text} має бути більшою за нуль")

    return {
        "id": int(expense_id),
        "date": row["date"],
        "category": row["category"],
        "amount": amount,
        "required": row["required"].strip().lower() == "true",
    }


def read_expenses(file):
    """Читає витрати з відкритого текстового файлу.

    Повертає (правильні витрати, список попереджень про пропущені рядки).
    Якщо бракує стовпців — піднімає InvalidExpenseError.
    """
    reader = csv.DictReader(file)
    check_columns(reader.fieldnames)
    expenses = []
    warnings = []
    for row in reader:
        try:
            expenses.append(parse_expense(row))
        except InvalidExpenseError as error:
            warnings.append(f"Пропущено {error}")
        except KeyError as error:
            warnings.append(f"Пропущено рядок: немає стовпця {error}")
    return expenses, warnings


def load_expenses(path):
    """Читає витрати з файлу на диску.

    Якщо файлу немає, FileNotFoundError передається далі — його обробляє той, хто викликав.
    """
    with open(path, encoding="utf-8") as file:
        return read_expenses(file)


def load_expenses_from_bytes(data):
    """Читає витрати із завантаженого файлу (байти). Неправильне кодування → UnicodeDecodeError."""
    text = data.decode("utf-8")
    return read_expenses(io.StringIO(text))
