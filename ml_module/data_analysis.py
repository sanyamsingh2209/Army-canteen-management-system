# ml_module/data_analysis.py

import pandas as pd
import matplotlib.pyplot as plt

def sales_summary(df):
    """
    Generate summary statistics of sales.
    df must have columns: ['date', 'product', 'quantity']
    """
    summary = df.groupby("product")["quantity"].sum().reset_index()
    return summary

def plot_sales_trend(df, product_name):
    """
    Plot sales trend for a given product.
    """
    product_data = df[df["product"] == product_name]
    plt.figure(figsize=(8, 4))
    plt.plot(product_data["date"], product_data["quantity"], marker="o")
    plt.title(f"Sales Trend - {product_name}")
    plt.xlabel("Date")
    plt.ylabel("Quantity Sold")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Example usage
    data = {
        "date": pd.date_range(start="2025-09-01", periods=10, freq="D"),
        "product": ["Milk"] * 10,
        "quantity": [10, 12, 15, 14, 18, 20, 22, 19, 25, 28],
    }
    df = pd.DataFrame(data)

    print(sales_summary(df))
    plot_sales_trend(df, "Milk")
