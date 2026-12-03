# Sales Performance Analysis Dashboard

## Project overview
This project explores a sample sales dataset and presents key performance indicators and charts for sales and profit.

## Dataset
- File: `data/sales_data.csv`
- 600 simulated order records covering 2025
- Fields: Order_ID, Order_Date, Region, Category, Product, Quantity, Unit_Price, Discount, Sales, Profit
- **Important:** The data is simulated for learning and demonstration. It is not real company data.

## Visualizations
- Monthly sales and profit trend
- Sales by region
- Sales share by category
- Top products by sales

## How to view
1. Open `dashboard.html` in a web browser while connected to the internet (Plotly is loaded from its CDN).
2. Or import `data/sales_data.csv` into Power BI Desktop and create visuals using the fields above.

## Suggested Power BI visuals
- Cards: Sum of Sales, Sum of Profit, Count of Order_ID
- Line chart: Order_Date (Month) vs Sum of Sales and Sum of Profit
- Clustered column chart: Region vs Sum of Sales
- Donut chart: Category vs Sum of Sales
- Bar chart: Product vs Sum of Sales (sort descending; Top N 8)

## GitHub workflow
```bash
git init
git add .
git commit -m "Initial commit: sales analysis dashboard"
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

## Tools
- CSV dataset
- HTML, CSS and Plotly.js dashboard
- Python and pandas/matplotlib chart-generation script
