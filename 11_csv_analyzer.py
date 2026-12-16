
import pandas as pd
from datetime import datetime
import os

FILE = "sales_data.csv"


def analyze_sales():

    # Check if CSV file exists
    if not os.path.exists(FILE):
        print("Dataset not found!")
        return

    # Read CSV dataset
    data = pd.read_csv(FILE)

    # Remove unnecessary spaces from column names
    data.columns = data.columns.str.strip()

    # Calculate revenue
    data["Revenue"] = data["Units"] * data["Price"]

    # Display sales analysis
    print("\n====== SALES ANALYSIS ======")

    print("Total products:", len(data))
    print("Total units sold:", data["Units"].sum())
    print("Total Revenue:", data["Revenue"].sum())
    print("Average revenue:", round(data["Revenue"].mean(), 2))

    # Find best performing product
    best_product = data.loc[data["Revenue"].idxmax()]

    print("\nBest performing product:")
    print(best_product["Product"])
    print("Revenue:", best_product["Revenue"])

    # Generate sales report
    report = f"""
SALES ANALYSIS REPORT
Generated: {datetime.now()}

Total products: {len(data)}
Total units: {data['Units'].sum()}
Total Revenue: {data['Revenue'].sum()}
Average Revenue: {data['Revenue'].mean():.2f}

Top product: {best_product['Product']}
"""

    # Save report
    with open("sales_report.txt", "w") as file:
        file.write(report)

    # Export analyzed data
    data.to_csv("analyzed_sales.csv", index=False)

    print("\nReports exported successfully!")
    print("Sales report saved as sales_report.txt")
    print("Analyzed data saved as analyzed_sales.csv")


# Execute program
if __name__ == "__main__":
    analyze_sales()
