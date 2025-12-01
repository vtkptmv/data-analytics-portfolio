import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

if __name__ == "__main__":
# CSV
    csv_file = os.path.join(os.path.dirname(__file__), '../data/Sample_-_Superstore.csv')
    df = pd.read_csv(csv_file)

# Створення папки для збереження графіків
    output_dir = os.path.join(os.path.dirname(__file__), '../output/figures')
    os.makedirs(output_dir, exist_ok=True)

# Перетворення дати
    df['Order Date'] = pd.to_datetime(df['Order Date'])

# Встановлюємо snapshot_date (на день після останнього замовлення)
    snapshot_date = df['Order Date'].max() + pd.Timedelta(days=1)

# Групування по клієнтах
    rfm = df.groupby('Customer ID').agg({
        'Order Date': lambda x: (snapshot_date - x.max()).days,  # Recency
        'Order ID': 'nunique',                                   # Frequency
        'Sales': 'sum'                                           # Monetary
    })

    # Перейменування колонок
    rfm.columns = ['Recency', 'Frequency', 'Monetary']

    # Перегляд перших 5 рядків
    print("\n=== RFM table ===")
    print(rfm.head())

    # Розподіл Recency
    plt.figure(figsize=(8,4))
    sns.histplot(rfm['Recency'], bins=20, kde=False, color='skyblue')
    plt.title('Розподіл Recency (активність клієнтів)')
    plt.xlabel('Днів з останнього замовлення')
    plt.ylabel('Кількість клієнтів')

    save_path = os.path.join(output_dir, "2_1_rfm_recency_hist.png")
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    # plt.show()
    plt.close()

    # Розподіл Frequency
    plt.figure(figsize=(8,4))
    sns.histplot(rfm['Frequency'], bins=20, kde=False, color='orange')
    plt.title('Розподіл Frequency (лояльність клієнтів)')
    plt.xlabel('Кількість замовлень')
    plt.ylabel('Кількість клієнтів')

    save_path = os.path.join(output_dir, "2_2_rfm_frequency_hist.png")
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    # plt.show()
    plt.close()

    # Розподіл Monetary
    plt.figure(figsize=(8,4))
    sns.histplot(rfm['Monetary'], bins=20, kde=False, color='green')
    plt.title('Розподіл Monetary (цінність клієнтів)')
    plt.xlabel('Сума покупок')
    plt.ylabel('Кількість клієнтів')

    save_path = os.path.join(output_dir, "2_3_rfm_monetary_hist.png")
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    # plt.show()
    plt.close()

    # Топ клієнтів за Monetary
    top_customers = rfm.sort_values("Monetary", ascending=False).head(10)
    print("\n=== Топ 10 клієнтів за доходом ===")
    print(top_customers)

    # --- Створення R/F/M Score (4 квантилі, стандартний підхід) ---
    rfm['R_Score'] = pd.qcut(rfm['Recency'], 4, labels=[4,3,2,1])
    rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 4, labels=[1,2,3,4])
    rfm['M_Score'] = pd.qcut(rfm['Monetary'], 4, labels=[1,2,3,4])

    # --- Загальний RFM Score ---
    rfm['RFM_Score'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)

    # --- Pivot table для heatmap (середній доход по F та R) ---
    rfm_pivot = rfm.pivot_table(
        index='F_Score',
        columns='R_Score',
        values='Monetary',
        aggfunc='mean',
        observed=False
    )
    print(rfm_pivot)

    # --- Heatmap ---
    plt.figure(figsize=(8,6))
    sns.heatmap(rfm_pivot, annot=True, fmt=".0f", cmap="YlGnBu")
    plt.title("Heatmap RFM (середній доход по сегментах)")
    plt.xlabel("Recency Score")
    plt.ylabel("Frequency Score")
    plt.tight_layout()

    save_path = os.path.join(output_dir, "2_4_rfm_heatmap.png")
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    # plt.close()
    plt.show()

    # --- Визначення High Value та At Risk клієнтів ---
    high_value = rfm[(rfm['R_Score'] >= 3) & (rfm['F_Score'] >= 3) & (rfm['M_Score'] >= 3)]
    at_risk = rfm[(rfm['R_Score'] <= 2) & (rfm['F_Score'] >= 3)]

    print("\n=== High Value Customers ===")
    print(high_value[['Recency','Frequency','Monetary']].head())
    print("Кількість High Value клієнтів:", high_value.shape[0])

    print("\n=== At Risk Customers ===")
    print(at_risk[['Recency','Frequency','Monetary']].head())
    print("Кількість At Risk клієнтів:", at_risk.shape[0])

    # --- Scatterplot High Value vs At Risk ---
    plt.figure(figsize=(10,6))

    # High Value клієнти
    plt.scatter(high_value['Recency'], high_value['Monetary'], 
                c='green', label='High Value', s=100, alpha=0.6, edgecolors='k')

    # At Risk клієнти
    plt.scatter(at_risk['Recency'], at_risk['Monetary'], 
                c='red', label='At Risk', s=100, alpha=0.6, edgecolors='k')

    plt.xlabel('Recency (днів з останнього замовлення)')
    plt.ylabel('Monetary (сума покупок)')
    plt.title('High Value vs At Risk Customers')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    save_path = os.path.join(output_dir, "2_5_rfm_scatter_highvalue_vs_atrisk.png")
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    # plt.show()
    plt.close()
