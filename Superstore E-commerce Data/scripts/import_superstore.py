import pandas as pd
import sqlite3
import os

# Шляхи до файлів
csv_file = os.path.join(os.path.dirname(__file__), '../data/Sample_-_Superstore.csv')
base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sqlite_file = os.path.join(base_dir, 'data', 'superstore_e_commerce_data.sqlite')
excel_file = os.path.join(base_dir, 'data', 'Sample_-_Superstore_clean.xlsx')

# === 1. Читаємо CSV ===
df = pd.read_csv(csv_file, encoding='cp1252')
print("CSV прочитано. Кількість рядків:", len(df))

# === 2. Конвертація дат у формат YYYY-MM-DD ===
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%m/%d/%Y")

# Перетворюємо в текстовий ISO формат
df["Order Date"] = df["Order Date"].dt.strftime("%Y-%m-%d")
df["Ship Date"] = df["Ship Date"].dt.strftime("%Y-%m-%d")

print("Формат дат перетворено у YYYY-MM-DD")

# === 3. ЗБЕРЕЖЕННЯ ОНОВЛЕНОГО CSV ===
df.to_csv(csv_file, index=False)
print("CSV оновлено з новим форматом дат.")

# === 4. Створення Excel-файлу ===
df.to_excel(excel_file, index=False)
print("Створено Excel-файл:", excel_file)

# === 5. Підключення до SQLite ===
conn = sqlite3.connect(sqlite_file)

# === 6. Завантаження в таблицю Sales ===
df.to_sql("Sales", conn, if_exists="replace", index=False)
print("Дані імпортовано у таблицю 'Sales'")

# === 7. Закриття ===
conn.close()
print("Готово! База створена і Excel файл підготовлено.")
