import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference, PieChart
from openpyxl.utils import get_column_letter
from datetime import datetime
import random
import os

# ---------------- SETTINGS ----------------

OUTPUT_FILE = "Business_Sales_Report.xlsx"

products = [
    ("HP Laptop", "Electronics", 65000, 48000),
    ("Wireless Mouse", "Accessories", 1200, 600),
    ("Keyboard", "Accessories", 2500, 1300),
    ("Monitor", "Electronics", 18000, 12500),
    ("Flash Disk", "Storage", 800, 350),
    ("Headphones", "Accessories", 3500, 1900),
    ("Printer", "Electronics", 22000, 16000),
    ("External Hard Drive", "Storage", 8500, 6000)
]

# ---------------- GENERATE DATA ----------------

def generate_sales():

    records = []

    for sale_id in range(1, 101):

        product = random.choice(products)

        name = product[0]
        category = product[1]
        price = product[2]
        cost = product[3]

        quantity = random.randint(1, 10)

        revenue = price * quantity
        profit = (price - cost) * quantity

        records.append([
            sale_id,
            datetime.now().strftime("%Y-%m-%d"),
            name,
            category,
            price,
            quantity,
            revenue,
            profit
        ])

    return records


# ---------------- WORKBOOK SETUP ----------------

def create_workbook(records):

    workbook = Workbook()

    sales_sheet = workbook.active
    sales_sheet.title = "Sales Data"

    summary_sheet = workbook.create_sheet("Summary")
    product_sheet = workbook.create_sheet("Product Analysis")

    # ---------------- SALES DATA ----------------

    headers = [
        "Sale ID",
        "Date",
        "Product",
        "Category",
        "Unit Price",
        "Quantity",
        "Revenue",
        "Profit"
    ]

    sales_sheet.append(headers)

    for record in records:
        sales_sheet.append(record)

    # ---------------- SUMMARY ----------------

    total_revenue = sum(record[6] for record in records)
    total_profit = sum(record[7] for record in records)
    total_units = sum(record[5] for record in records)

    summary_sheet.append(["BUSINESS SALES REPORT"])
    summary_sheet.append(["Generated:", datetime.now().strftime("%Y-%m-%d %H:%M")])
    summary_sheet.append([])
    summary_sheet.append(["PERFORMANCE METRIC", "VALUE"])
    summary_sheet.append(["Total Transactions", len(records)])
    summary_sheet.append(["Total Units Sold", total_units])
    summary_sheet.append(["Total Revenue (KSh)", total_revenue])
    summary_sheet.append(["Total Profit (KSh)", total_profit])

    # ---------------- PRODUCT ANALYSIS ----------------

    product_sheet.append([
        "Product",
        "Units Sold",
        "Total Revenue",
        "Total Profit"
    ])

    product_summary = {}

    for record in records:

        name = record[2]

        if name not in product_summary:
            product_summary[name] = {
                "quantity": 0,
                "revenue": 0,
                "profit": 0
            }

        product_summary[name]["quantity"] += record[5]
        product_summary[name]["revenue"] += record[6]
        product_summary[name]["profit"] += record[7]

    for name, data in product_summary.items():

        product_sheet.append([
            name,
            data["quantity"],
            data["revenue"],
            data["profit"]
        ])

    # ---------------- FORMATTING ----------------

    header_fill = PatternFill(
        fill_type="solid",
        fgColor="17365D"
    )

    header_font = Font(
        color="FFFFFF",
        bold=True,
        size=11
    )

    thin_border = Border(
        bottom=Side(style="thin", color="D9E2F3")
    )

    for sheet in workbook.worksheets:

        sheet.freeze_panes = "A2"

        for cell in sheet[1]:

            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center")

        for row in sheet.iter_rows():

            for cell in row:
                cell.border = thin_border

        for column in sheet.columns:

            max_length = 0
            column_letter = get_column_letter(column[0].column)

            for cell in column:

                if cell.value is not None:
                    max_length = max(
                        max_length,
                        len(str(cell.value))
                    )

            sheet.column_dimensions[column_letter].width = min(
                max_length + 4, 35
            )

    # ---------------- SUMMARY FORMATTING ----------------

    summary_sheet.merge_cells("A1:B1")

    summary_sheet["A1"].font = Font(
        size=18,
        bold=True,
        color="FFFFFF"
    )

    summary_sheet["A1"].fill = header_fill
    summary_sheet["A1"].alignment = Alignment(horizontal="center")

    for cell in summary_sheet[4]:

        cell.fill = header_fill
        cell.font = header_font

    # ---------------- BAR CHART ----------------

    chart = BarChart()

    chart.title = "Product Revenue Analysis"
    chart.y_axis.title = "Revenue (KSh)"
    chart.x_axis.title = "Products"
    chart.style = 10

    data = Reference(
        product_sheet,
        min_col=3,
        min_row=1,
        max_row=product_sheet.max_row
    )

    categories = Reference(
        product_sheet,
        min_col=1,
        min_row=2,
        max_row=product_sheet.max_row
    )

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    chart.height = 10
    chart.width = 20

    product_sheet.add_chart(chart, "F2")

    # ---------------- PIE CHART ----------------

    pie = PieChart()

    pie.title = "Revenue by Product"

    pie_data = Reference(
        product_sheet,
        min_col=3,
        min_row=1,
        max_row=product_sheet.max_row
    )

    pie_categories = Reference(
        product_sheet,
        min_col=1,
        min_row=2,
        max_row=product_sheet.max_row
    )

    pie.add_data(pie_data, titles_from_data=True)
    pie.set_categories(pie_categories)

    pie.height = 9
    pie.width = 13

    summary_sheet.add_chart(pie, "D4")

    # ---------------- SAVE REPORT ----------------

    workbook.save(OUTPUT_FILE)

    print("\n===================================")
    print("       EXCEL REPORT GENERATED")
    print("===================================")
    print("Transactions:", len(records))
    print("Total units sold:", total_units)
    print("Total revenue: KSh", f"{total_revenue:,.2f}")
    print("Total profit: KSh", f"{total_profit:,.2f}")
    print("Best-selling product:",
          max(product_summary.items(),
              key=lambda item: item[1]["quantity"])[0])
    print("File:", os.path.abspath(OUTPUT_FILE))


# ---------------- MAIN PROGRAM ----------------

def main():

    print("BUSINESS REPORT GENERATOR")
    print("-------------------------")

    records = generate_sales()

    print("Generating 100 sales records...")

    create_workbook(records)

    print("\nReport generation completed!")


if __name__ == "__main__":
    main()