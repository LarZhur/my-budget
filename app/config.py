"""Налаштування: шляхи до файлів і межі класифікації."""
from pathlib import Path

# Папка проєкту (my_budget) — рахуємо від цього файлу, а не від того, звідки запустили програму
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "expenses.csv"

# Межі класифікації (грн), обрані мною
SMALL_LIMIT = 200
MEDIUM_LIMIT = 1000
