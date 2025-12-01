import pandas as pd
import matplotlib.pyplot as plt
import os

# --- CSV ---
csv_file = os.path.join(os.path.dirname(__file__), '../data/Sample_-_Superstore.csv')
df = pd.read_csv(csv_file)
df['Order Date'] = pd.to_datetime(df['Order Date'])

# --- Фільтрація останніх 18 місяців ---
max_date = df['Order Date'].max()
cutoff_date = max_date - pd.DateOffset(months=18)

df_18m = df[df['Order Date'] >= cutoff_date]

# --- Папка для графіків ---
output_dir = os.path.join(os.path.dirname(__file__), '../output/figures')
os.makedirs(output_dir, exist_ok=True)

# --- RFM за 18 місяців ---
snapshot_date = df_18m['Order Date'].max() + pd.Timedelta(days=1)

rfm = df_18m.groupby('Customer ID').agg({
    'Order Date': lambda x: (snapshot_date - x.max()).days,  # Recency
    'Order ID': 'nunique',                                   # Frequency
    'Sales': 'sum'                                           # Monetary
})
rfm.columns = ['Recency', 'Frequency', 'Monetary']

# --- RFM scoring ---
rfm['R_Score'] = pd.qcut(rfm['Recency'], 4, labels=[4,3,2,1])
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 4, labels=[1,2,3,4])
rfm['M_Score'] = pd.qcut(rfm['Monetary'], 4, labels=[1,2,3,4])

# --- At Risk: Recency низький, Frequency високий ---
at_risk = rfm[(rfm['R_Score'].astype(int) <= 2) & (rfm['F_Score'].astype(int) >= 3)]

num_at_risk = at_risk.shape[0]
avg_profit_per_customer = at_risk['Monetary'].mean()

print("=== ВИХІДНІ ДАНІ ===")
print(f"Кількість At Risk клієнтів: {num_at_risk}")
print(f"Середній прибуток на At Risk клієнта: ${avg_profit_per_customer:.2f}\n")

# --- Симуляція повернення ---
return_rates = [0.05, 0.10, 0.20]
returned_customers = [int(num_at_risk * r) for r in return_rates]
additional_profit_18m = [num_at_risk * r * avg_profit_per_customer for r in return_rates]
forecast_6m = [p / 3 for p in additional_profit_18m]
profit_per_returned = [p / rc if rc > 0 else 0 for p, rc in zip(additional_profit_18m, returned_customers)]

# --- Таблиця результатів ---
df_results = pd.DataFrame({
    '5%': [returned_customers[0], additional_profit_18m[0], forecast_6m[0], profit_per_returned[0]],
    '10%': [returned_customers[1], additional_profit_18m[1], forecast_6m[1], profit_per_returned[1]],
    '20%': [returned_customers[2], additional_profit_18m[2], forecast_6m[2], profit_per_returned[2]]
}, index=[
    'Повернулися клієнти',
    'Додатковий прибуток (18 міс)',
    'Прогноз на 6 міс',
    'Середній прибуток на одного повернутого'
])

# --- Форматування ---
df_results_display = df_results.copy().astype(object)
for row in df_results_display.index:
    if "клієнт" in row:
        df_results_display.loc[row] = df_results.loc[row].astype(int)
    else:
        df_results_display.loc[row] = df_results.loc[row].map(lambda x: f"{x:.2f}")

print("=== ПРОМІЖНІ РЕЗУЛЬТАТИ ===")
print(df_results_display)
print()

# --- Візуалізація ---
plt.figure(figsize=(8,5))
plt.bar(['5%','10%','20%'], additional_profit_18m)
plt.title('Додатковий прибуток від повернення At Risk клієнтів')
plt.xlabel('Відсоток повернення')
plt.ylabel('Додатковий прибуток ($)')
for i, profit in enumerate(additional_profit_18m):
    plt.text(i, profit + 50, f'{profit:.2f}', ha='center')
plt.tight_layout()
plot_path = os.path.join(output_dir, "ar_2_at_risk_profit.png")
plt.savefig(plot_path, dpi=300)
plt.close()

# --- Загальний прибуток за 18 місяців ---
total_profit_18m = df_18m['Sales'].sum()

# --- Прогнози ---
forecast_without_return = total_profit_18m / 3  # середнє за 6 міс

forecast_with_return = [
    forecast_without_return + forecast_6m[0],
    forecast_without_return + forecast_6m[1],
    forecast_without_return + forecast_6m[2]
]

# --- Приріст (%) ---
increase_pct = [(fr - forecast_without_return) / forecast_without_return * 100 for fr in forecast_with_return]

print("=== ЗАГАЛЬНИЙ ВИСНОВОК ПО ПРОГНОЗУ НА 6 МІСЯЦІВ ===")

print(f"Базовий прогноз на без повернення: ${forecast_without_return:.2f}")
print()
print(f"Прогноз при поверненні 5%: ${forecast_with_return[0]:.2f}  (Приріст: {increase_pct[0]:.2f}%)")
print(f"Додатковий прибуток 5%: ${additional_profit_18m[0]:.2f}")
print()
print(f"Прогноз при поверненні 10%: ${forecast_with_return[1]:.2f}  (Приріст: {increase_pct[1]:.2f}%)")
print(f"Додатковий прибуток 10%: ${additional_profit_18m[1]:.2f}")
print()
print(f"Прогноз при поверненні 20%: ${forecast_with_return[2]:.2f}  (Приріст: {increase_pct[2]:.2f}%)")
print(f"Додатковий прибуток 20%: ${additional_profit_18m[2]:.2f}")
print()