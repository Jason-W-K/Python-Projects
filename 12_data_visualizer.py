import pandas as pd
import matplotlib.pyplot as plt

data=pd.read_csv("sales_data.csv")
data.columns = data.columns.str.strip()

data["Revenue"]= data["Units"] *data["Price"]

print("======= SALES VISUALIZATION ======== ")

print("Products:", len(data))
print("Total Revenue:", data["Revenue"].sum())

plt.figure(figsize=(9,5))

plt.bar(data["Product"], data["Revenue"])

plt.title("Product Revenue Analysis")
plt.xlabel("Products")
plt.ylabel("Revenue (Ksh)")

plt.xticks(rotation=35)
plt.tight_layout()

plt.savefig("sales_chart.png")
plt.show()

print("Chart generated successfully!")
