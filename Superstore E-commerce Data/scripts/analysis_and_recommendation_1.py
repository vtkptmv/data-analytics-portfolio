import pandas as pd
import matplotlib.pyplot as plt
import os

# --- CSV ---
csv_file = os.path.join(os.path.dirname(__file__), '../data/Sample_-_Superstore.csv')
df = pd.read_csv(csv_file) 
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Створення папки для графіків
output_dir = os.path.join(os.path.dirname(__file__), '../output/figures')
os.makedirs(output_dir, exist_ok=True)

print(f"=== КОМБІНОВАНЕ ОБМЕЖЕННЯ ЗНИЖОК ===")
print(f"УМОВА 1: Central/South, Furniture (Tables/Bookcases), Office Supplies (Fasteners/Supplies) - знижки >20% → 20%")
print(f"УМОВА 2: Всі інші - знижки >30% → 30%\n")

# --- Розділення періодів ---
recent_date = df['Order Date'].max()
analysis_cutoff = recent_date - pd.DateOffset(months=6)
analysis_data = df[df['Order Date'] >= analysis_cutoff].copy()

forecast_cutoff = recent_date - pd.DateOffset(months=18)
forecast_data = df[df['Order Date'] >= forecast_cutoff].copy()

# --- Функція прибутку ---
def recalc_profit(row, original_discount, new_discount):
    sales = row['Sales']
    original_profit = row['Profit']
    discount_savings = sales * (original_discount - new_discount)
    return original_profit + discount_savings * 0.6

# --- Умови ---
def apply_conditions(data):
    data = data.copy()

    mask1 = (
        (data['Region'].isin(['Central', 'South'])) &
        (
            ((data['Category'] == 'Furniture') & (data['Sub-Category'].isin(['Tables', 'Bookcases']))) |
            ((data['Category'] == 'Office Supplies') & (data['Sub-Category'].isin(['Fasteners', 'Supplies'])))
        ) &
        (data['Discount'] > 0.2)
    )

    mask2 = (~mask1) & (data['Discount'] > 0.3)
    total_mask = mask1 | mask2

    for idx in data[total_mask].index:
        old = data.loc[idx, 'Discount']
        new = 0.2 if mask1.loc[idx] else 0.3
        data.loc[idx, 'Profit'] = recalc_profit(data.loc[idx], old, new)
        data.loc[idx, 'Discount'] = new

    return data, mask1, mask2

# --- 6-місячний аналіз ---
df_mod_6m, mask1_6m, mask2_6m = apply_conditions(analysis_data)

# Підсумки по умовах
def summarize(before, after, mask, label):
    b = before[mask]['Profit'].sum()
    a = after[mask]['Profit'].sum()
    print(f"\n=== {label} ===")
    print(f"Транзакцій: {mask.sum()}")
    print(f"Прибуток ДО змін: ${b:,.2f}")
    print(f"Прибуток ПІСЛЯ змін: ${a:,.2f}")
    return b, a

p1_before, p1_after = summarize(analysis_data, df_mod_6m, mask1_6m, "УМОВА 1")
p2_before, p2_after = summarize(analysis_data, df_mod_6m, mask2_6m, "УМОВА 2")

total_before = p1_before + p2_before
total_after = p1_after + p2_after

print(f"\n=== ЗАГАЛЬНО ПО УМОВАМ ЗА 6 МІСЯЦІВ ===")
print(f"Прибуток ДО змін: ${total_before:,.2f}")
print(f"Прибуток ПІСЛЯ змін: ${total_after:,.2f}")

# --- Загальний потенційний ефект ---

all_before = analysis_data['Profit'].sum()
all_after = df_mod_6m['Profit'].sum()
all_diff = all_after - all_before
all_diff_pct = all_diff / abs(all_before) * 100

print(f"\n=== ЗАГАЛЬИЙ ПОТЕНЦІЙНИЙ ПРИБУТОК ===")
print(f"Загальний прибуток (факт): ${all_before:,.2f}")
print(f"Потенційний прибуток (за новою політикою знижок): ${all_after:,.2f}")
print(f"Різниця: ${all_diff:,.2f} ({all_diff_pct:+.2f}%)")

# --- ПРОГНОЗ НА 6 МІСЯЦІВ ---
# 1) базовий прогноз (оригінальні дані)
baseline_monthly = forecast_data['Profit'].sum() / 18
forecast_without_changes = baseline_monthly * 6

# 2) прогноз із новими знижками
forecast_mod, _, _ = apply_conditions(forecast_data)
baseline_mod_monthly = forecast_mod['Profit'].sum() / 18
forecast_with_changes = baseline_mod_monthly * 6

forecast_diff = forecast_with_changes - forecast_without_changes
forecast_pct = forecast_diff / abs(forecast_without_changes) * 100

print(f"\n=== ПРОГНОЗ НА 6 МІСЯЦІВ ===")
print(f"Базовий прогноз без змін: ${forecast_without_changes:,.2f}")
print(f"Прогноз із змінами: ${forecast_with_changes:,.2f}")
print(f"Додатковий прибуток: ${forecast_diff:,.2f} ({forecast_pct:+.2f}%)")


# --- Візуалізація ---
plt.figure(figsize=(15,5))

plt.subplot(1,2,1)
plt.bar(['Умова 1', 'Умова 2'], [p1_after - p1_before, p2_after - p2_before],
        color=['#66b3ff','#99ff99'])
plt.title("Додатковий прибуток по умовах (6 міс)")
plt.ylabel("Зміна прибутку ($)")

plt.subplot(1,2,2)
plt.bar(['До змін','Після змін'], [total_before, total_after], color=['#ff9999','#66b3ff'])
plt.title("Сумарний прибуток за 6 місяців")
plt.ylabel("Прибуток ($)")

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "ar_1_discount_conditions_summary.png"), dpi=300)
plt.close()

print(f"\nГрафік збережено у {output_dir}")
