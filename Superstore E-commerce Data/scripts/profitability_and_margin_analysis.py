import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Дизайн графіків
plt.style.use("ggplot")
sns.set_theme()

# Завантаження CSV
csv_file = os.path.join(os.path.dirname(__file__), '../data/Sample_-_Superstore.csv')
df = pd.read_csv(csv_file)

# Створення папки для збереження графіків
output_dir = os.path.join(os.path.dirname(__file__), '../output/figures')
os.makedirs(output_dir, exist_ok=True)

# --- 1. Продажі та прибуток по категоріях ---
category_stats = df.groupby("Category")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
category_stats["Profit Margin %"] = category_stats["Profit"] / category_stats["Sales"] * 100

print("\n=== Продажі, прибуток та маржа по категоріях ===")
print(category_stats)

# --- 2. Збиткові категорії ---
loss_categories = category_stats[category_stats["Profit"] < 0]
print("\n=== Збиткові категорії ===")
print(loss_categories)

# --- 3. Продажі та прибуток по підкатегоріях ---
subcat_stats = df.groupby("Sub-Category")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
subcat_stats["Profit Margin %"] = subcat_stats["Profit"] / subcat_stats["Sales"] * 100
print("\n=== Продажі, прибуток та маржа по підкатегоріях ===")
print(subcat_stats)

# --- 4. Візуалізація Sales vs Profit по категоріях ---
plt.figure(figsize=(8,5))
sns.barplot(x=category_stats.index, y=category_stats["Sales"], color="skyblue", label="Sales")
sns.barplot(x=category_stats.index, y=category_stats["Profit"], color="orange", label="Profit")
plt.ylabel("Amount")
plt.title("Sales vs Profit by Category")
plt.legend()
plt.tight_layout()

save_path = os.path.join(output_dir, "1_1_sales_vs_profit_by_category.png")
plt.savefig(save_path, dpi=300, bbox_inches='tight')
# plt.show()
plt.close()
