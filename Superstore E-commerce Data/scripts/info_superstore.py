import pandas as pd
import os

# Шлях до CSV
csv_file = os.path.join(os.path.dirname(__file__), '../data/Sample_-_Superstore.csv')

# Читаємо CSV
df = pd.read_csv(csv_file)
# df = pd.read_csv(csv_file)

# --- 1. Основна інформація ---
print("=== Основна інформація про дані ===")
print(df.info())  # Кількість колонок, типи даних, кількість ненульових значень

# --- 2. Перші 5 рядків ---
print("\n=== Перші 5 рядків ===")
print(df.head())

# --- 3. Розмір даних ---
print("\n=== Розмір даних ===")
print(f"Рядки: {df.shape[0]}, Колонки: {df.shape[1]}")

# --- 4. Статистика для числових колонок ---
print("\n=== Статистика числових колонок ===")
print(df.describe())

# --- 5. Пропущені значення ---
print("\n=== Кількість пропущених значень по колонках ===")
print(df.isnull().sum())

# --- 6. Типи колонок ---
print("\n=== Типи колонок ===")
print(df.dtypes)

# --- 7. Перевірка дублікатів ---
duplicates_count = df.duplicated().sum()
print("\n=== Перевірка дублікатів ===")
print(f"Кількість дублікатів: {duplicates_count}")

if duplicates_count > 0:
    print("\n=== Перші 5 дублікованих рядків ===")
    print(df[df.duplicated()].head())
