import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os  

# --- CSV ---
csv_file = os.path.join(os.path.dirname(__file__), '../data/Sample_-_Superstore.csv')
df = pd.read_csv(csv_file)
# df = pd.read_csv(csv_file)

# Створення папки для збереження графіків
output_dir = os.path.join(os.path.dirname(__file__), '../output/figures')
os.makedirs(output_dir, exist_ok=True)

# --- Основні таблиці для аналізу ---

# --- 1. Середній Profit по Discount ---
profit_by_discount = df.groupby('Discount', observed=False)['Profit'].mean().reset_index()
print("=== Середній Profit по Discount ===")
print(profit_by_discount.head(10))  # перші 10 для прикладу

# --- 2. Середній Profit по категоріях ---
profit_by_category = df.groupby('Category')[['Profit','Sales']].agg({'Profit':'mean','Sales':'sum'}).reset_index()
profit_by_category['Profit Margin %'] = (profit_by_category['Profit'] / profit_by_category['Sales'])*100
print("\n=== Середній Profit по категоріях ===")
print(profit_by_category)

# --- 3. Середній Profit по підкатегоріях ---
profit_by_subcategory = df.groupby('Sub-Category')[['Profit','Sales']].agg({'Profit':'mean','Sales':'sum'}).reset_index()
profit_by_subcategory['Profit Margin %'] = (profit_by_subcategory['Profit'] / profit_by_subcategory['Sales'])*100
print("\n=== Середній Profit по підкатегоріях ===")
print(profit_by_subcategory)

# --- Візуалізації ---

# Scatterplot Discount vs Profit
plt.figure(figsize=(10,6))
sns.scatterplot(data=df, x='Discount', y='Profit', alpha=0.6)
sns.regplot(data=df, x='Discount', y='Profit', scatter=False, color='red')
plt.title('Вплив знижок на прибуток')
plt.xlabel('Discount')
plt.ylabel('Profit')
plt.grid(True)
plt.tight_layout()

save_path = os.path.join(output_dir, "3_1_sales_profit_by_discount.png")
plt.savefig(save_path, dpi=300, bbox_inches='tight')
# plt.show()
plt.close()

# Boxplot по категоріях
plt.figure(figsize=(12,6))
sns.boxplot(data=df, x='Category', y='Profit')
plt.title('Прибуток по категоріях')

save_path = os.path.join(output_dir, "3_2_profit_boxplot_by_category.png")
plt.savefig(save_path, dpi=300, bbox_inches='tight')
# plt.show()
plt.close()


# Середній Profit за Discount bins
df['Discount_bin'] = pd.cut(df['Discount'], bins=[0,0.1,0.2,0.3,0.4,0.5,1])
profit_by_discount_bin = df.groupby('Discount_bin', observed=False)['Profit'].mean().reset_index()

plt.figure(figsize=(10,5))
sns.barplot(data=profit_by_discount_bin, x='Discount_bin', y='Profit', color='violet')  # замість palette
plt.title('Середній прибуток по діапазонах знижок')
plt.xticks(rotation=45)
plt.tight_layout()

save_path = os.path.join(output_dir, "3_3_avg_profit_by_discount_bin.png")
plt.savefig(save_path, dpi=300, bbox_inches='tight')
# plt.show()
plt.close()
