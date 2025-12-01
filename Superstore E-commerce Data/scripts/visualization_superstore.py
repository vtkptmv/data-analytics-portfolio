import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Дизайн
plt.style.use("ggplot")
sns.set_theme()

# Шлях до CSV
csv_file = os.path.join(os.path.dirname(__file__), '../data/Sample_-_Superstore.csv')

# Читаємо CSV
df = pd.read_csv(csv_file)

# Створення папки для збереження графіків
output_dir = os.path.join(os.path.dirname(__file__), '../output/figures')
os.makedirs(output_dir, exist_ok=True)

# print("Columns:", df.columns)

# --- 1. Продажі по категоріях ---
# Показує загальні продажі в кожній з основних категорій. Дає розуміння, який сегмент є найбільш прибутковим.
sales_by_category = df.groupby("Category")["Sales"].sum().sort_values()

plt.figure(figsize=(8,5))
sns.barplot(x=sales_by_category.values, y=sales_by_category.index)
plt.title("Total Sales by Category")
plt.xlabel("Sales")
plt.ylabel("Category")
plt.tight_layout()

save_path = os.path.join(output_dir, "v_1_sales_by_category.png")
plt.savefig(save_path, dpi=300, bbox_inches='tight')
# plt.show()
plt.close()

# --- 2. Продажі по підкатегоріях (Top 10) ---
# Деталізація продажів на нижчому рівні. Допомагає знайти конкретні товари, що приносять найбільше доходу.
sales_by_subcategories = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=sales_by_subcategories.values, y=sales_by_subcategories.index)
plt.title("Top 10 Sub-Categories by Sales")
plt.xlabel("Sales")
plt.ylabel("Sub-Category")
plt.tight_layout()

save_path = os.path.join(output_dir, "v_2_sales_by_subcategories.png")
plt.savefig(save_path, dpi=300, bbox_inches='tight')
# plt.show()
plt.close()

# --- 3. Топ-10 міст за продажами ---
# Показує географічний розподіл виручки. Можна виявити міста-лідери та потенційні ринки для розширення.
city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=city_sales.values, y=city_sales.index)
plt.title("Top 10 Cities by Sales")
plt.xlabel("Sales")
plt.ylabel("City")
plt.tight_layout()

save_path = os.path.join(output_dir, "v_3_city_sales.png")
plt.savefig(save_path, dpi=300, bbox_inches='tight')
# plt.show()
plt.close()

# --- 4. Вплив знижки на прибуток ---
# Допомагає зрозуміти, як знижки впливають на прибутковість. У Superstore зазвичай видно:
#   - високі знижки → негативний прибуток
#   - низькі знижки → кращий performance
plt.figure(figsize=(8,6))
sns.scatterplot(data=df, x="Discount", y="Profit", alpha=0.5)
plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

save_path = os.path.join(output_dir, "v_4_discount_vs_profit.png")
plt.tight_layout()
plt.savefig(save_path, dpi=300, bbox_inches='tight')
# plt.show()
plt.close()

# --- 5. Heatmap кореляцій ---
# Показує взаємозвʼязок між ключовими показниками
corr = df[["Sales", "Profit", "Discount", "Quantity"]].corr()
# print(corr)
plt.figure(figsize=(7,5))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")

save_path = os.path.join(output_dir, "v_5_correlation_heatmap.png")
plt.tight_layout()
plt.savefig(save_path, dpi=300, bbox_inches='tight')
# plt.show()
plt.close()
