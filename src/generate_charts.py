from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "sales_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
out = ROOT / "visuals"
out.mkdir(exist_ok=True)

monthly = df.groupby(df["Order_Date"].dt.to_period("M"))[["Sales", "Profit"]].sum()
monthly.plot(marker="o", figsize=(10, 5), title="Monthly Sales and Profit")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig(out / "monthly_sales_profit.png", dpi=160)
plt.close()

for field, title, filename in [
    ("Region", "Sales by Region", "sales_by_region.png"),
    ("Category", "Sales by Category", "sales_by_category.png"),
]:
    df.groupby(field)["Sales"].sum().sort_values(ascending=False).plot(kind="bar", figsize=(8, 5), title=title)
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(out / filename, dpi=160)
    plt.close()

df.groupby("Product")["Sales"].sum().nlargest(8).sort_values().plot(kind="barh", figsize=(9, 5), title="Top 8 Products by Sales")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig(out / "top_products.png", dpi=160)
plt.close()

print("Charts generated in the visuals folder.")
