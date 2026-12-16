import customtkinter as ctk
import sqlite3
from tkinter import messagebox
from datetime import datetime

# ---------------- SETTINGS ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

DATABASE = "inventory.db"


# ---------------- DATABASE ----------------

def connect_database():
    return sqlite3.connect(DATABASE)


def setup_database():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            product_name TEXT,
            quantity INTEGER,
            unit_price REAL,
            total REAL,
            sale_date TEXT
        )
    """)

    connection.commit()
    connection.close()


# ---------------- APPLICATION ----------------

class InventoryManager(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Inventory Management System")
        self.geometry("1100x720")
        self.minsize(850, 600)

        setup_database()
        self.create_interface()
        self.load_products()
        self.update_dashboard()

    # ---------------- INTERFACE ----------------

    def create_interface(self):

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        sidebar = ctk.CTkFrame(self, width=220)
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text="STOCK MANAGER",
            font=("Arial", 22, "bold")
        ).pack(pady=30)

        ctk.CTkLabel(
            sidebar,
            text="BUSINESS OVERVIEW",
            font=("Arial", 12, "bold")
        ).pack(pady=15)

        self.products_stat = ctk.CTkLabel(
            sidebar, text="Products: 0"
        )
        self.products_stat.pack(pady=10)

        self.stock_stat = ctk.CTkLabel(
            sidebar, text="Stock units: 0"
        )
        self.stock_stat.pack(pady=10)

        self.value_stat = ctk.CTkLabel(
            sidebar, text="Stock value: KSh 0"
        )
        self.value_stat.pack(pady=10)

        self.sales_stat = ctk.CTkLabel(
            sidebar, text="Total sales: KSh 0"
        )
        self.sales_stat.pack(pady=10)

        ctk.CTkButton(
            sidebar,
            text="Refresh Dashboard",
            command=self.refresh_all
        ).pack(pady=30, padx=15)

        # Main area
        main = ctk.CTkFrame(self)
        main.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)

        main.grid_columnconfigure(0, weight=1)
        main.grid_rowconfigure(3, weight=1)

        ctk.CTkLabel(
            main,
            text="Inventory Control Center",
            font=("Arial", 27, "bold")
        ).grid(row=0, column=0, padx=20, pady=20, sticky="w")

        # Product input
        form = ctk.CTkFrame(main)
        form.grid(row=1, column=0, sticky="ew", padx=15, pady=10)

        for column in range(4):
            form.grid_columnconfigure(column, weight=1)

        self.name_entry = ctk.CTkEntry(
            form, placeholder_text="Product name"
        )
        self.name_entry.grid(row=0, column=0, padx=5, pady=12)

        self.category_entry = ctk.CTkEntry(
            form, placeholder_text="Category"
        )
        self.category_entry.grid(row=0, column=1, padx=5, pady=12)

        self.price_entry = ctk.CTkEntry(
            form, placeholder_text="Price (KSh)"
        )
        self.price_entry.grid(row=0, column=2, padx=5, pady=12)

        self.quantity_entry = ctk.CTkEntry(
            form, placeholder_text="Quantity"
        )
        self.quantity_entry.grid(row=0, column=3, padx=5, pady=12)

        ctk.CTkButton(
            form,
            text="Add Product",
            command=self.add_product
        ).grid(row=1, column=0, columnspan=4, pady=10)

        # Search and actions
        actions = ctk.CTkFrame(main)
        actions.grid(row=2, column=0, sticky="ew", padx=15, pady=10)

        self.search_entry = ctk.CTkEntry(
            actions, placeholder_text="Search product..."
        )
        self.search_entry.pack(
            side="left", padx=10, pady=10, fill="x", expand=True
        )

        ctk.CTkButton(
            actions,
            text="Search",
            width=90,
            command=self.search_product
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            actions,
            text="Show All",
            width=90,
            command=self.load_products
        ).pack(side="left", padx=5)

        # Product table
        self.product_frame = ctk.CTkScrollableFrame(
            main,
            label_text="PRODUCT INVENTORY"
        )
        self.product_frame.grid(
            row=3, column=0, sticky="nsew", padx=15, pady=10
        )

        self.product_frame.grid_columnconfigure(0, weight=1)

        # Bottom actions
        bottom = ctk.CTkFrame(main)
        bottom.grid(row=4, column=0, sticky="ew", padx=15, pady=10)

        ctk.CTkButton(
            bottom,
            text="Record Sale",
            command=self.record_sale
        ).pack(side="left", padx=10, pady=10)

        ctk.CTkButton(
            bottom,
            text="Update Product",
            command=self.update_product
        ).pack(side="left", padx=10, pady=10)

        ctk.CTkButton(
            bottom,
            text="Delete Product",
            fg_color="#A83232",
            hover_color="#7D2020",
            command=self.delete_product
        ).pack(side="left", padx=10, pady=10)

        ctk.CTkButton(
            bottom,
            text="Sales Report",
            command=self.sales_report
        ).pack(side="right", padx=10, pady=10)

    # ---------------- ADD PRODUCT ----------------

    def add_product(self):

        name = self.name_entry.get().strip()
        category = self.category_entry.get().strip()

        try:
            price = float(self.price_entry.get())
            quantity = int(self.quantity_entry.get())

            if not name or not category:
                messagebox.showwarning(
                    "Missing information",
                    "Enter product name and category."
                )
                return

            if price < 0 or quantity < 0:
                messagebox.showwarning(
                    "Invalid values",
                    "Price and quantity cannot be negative."
                )
                return

            connection = connect_database()
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO products
                (name, category, price, quantity)
                VALUES (?, ?, ?, ?)
            """, (name, category, price, quantity))

            connection.commit()
            connection.close()

            self.clear_inputs()
            self.refresh_all()

            messagebox.showinfo(
                "Success", "Product registered successfully!"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid input",
                "Price must be a number and quantity must be an integer."
            )

    # ---------------- LOAD PRODUCTS ----------------

    def load_products(self, search=""):

        for widget in self.product_frame.winfo_children():
            widget.destroy()

        connection = connect_database()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM products
            WHERE name LIKE ? OR category LIKE ?
            ORDER BY id DESC
        """, (f"%{search}%", f"%{search}%"))

        products = cursor.fetchall()
        connection.close()

        for product in products:

            product_id, name, category, price, quantity = product

            row = ctk.CTkFrame(self.product_frame)
            row.pack(fill="x", padx=5, pady=5)

            description = (
                f"ID: {product_id} | {name} | {category} | "
                f"KSh {price:,.2f} | Stock: {quantity}"
            )

            ctk.CTkLabel(
                row,
                text=description,
                anchor="w"
            ).pack(side="left", padx=10, pady=12)

            if quantity <= 5:
                ctk.CTkLabel(
                    row,
                    text="LOW STOCK",
                    text_color="#FFAA33"
                ).pack(side="right", padx=10)

    # ---------------- SEARCH ----------------

    def search_product(self):

        keyword = self.search_entry.get().strip()
        self.load_products(keyword)

    # ---------------- UPDATE PRODUCT ----------------

    def update_product(self):

        product_id = ctk.CTkInputDialog(
            text="Enter product ID:",
            title="Update Product"
        ).get_input()

        if not product_id:
            return

        try:
            product_id = int(product_id)

            connection = connect_database()
            cursor = connection.cursor()

            cursor.execute(
                "SELECT * FROM products WHERE id = ?",
                (product_id,)
            )

            product = cursor.fetchone()

            if not product:
                connection.close()
                messagebox.showerror(
                    "Not found", "Product does not exist."
                )
                return

            new_price = ctk.CTkInputDialog(
                text="Enter new price:",
                title="Update Price"
            ).get_input()

            if new_price is None:
                connection.close()
                return

            new_quantity = ctk.CTkInputDialog(
                text="Enter new stock quantity:",
                title="Update Stock"
            ).get_input()

            if new_quantity is None:
                connection.close()
                return

            price = float(new_price)
            quantity = int(new_quantity)

            if price < 0 or quantity < 0:
                raise ValueError

            cursor.execute("""
                UPDATE products
                SET price = ?, quantity = ?
                WHERE id = ?
            """, (price, quantity, product_id))

            connection.commit()
            connection.close()

            self.refresh_all()
            messagebox.showinfo(
                "Success", "Product updated successfully!"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid input", "Enter a valid price and quantity."
            )

    # ---------------- DELETE PRODUCT ----------------

    def delete_product(self):

        product_id = ctk.CTkInputDialog(
            text="Enter product ID to delete:",
            title="Delete Product"
        ).get_input()

        if not product_id:
            return

        try:
            product_id = int(product_id)

            if not messagebox.askyesno(
                "Confirm deletion",
                "Are you sure you want to delete this product?"
            ):
                return

            connection = connect_database()
            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM products WHERE id = ?",
                (product_id,)
            )

            deleted = cursor.rowcount

            connection.commit()
            connection.close()

            self.refresh_all()

            if deleted:
                messagebox.showinfo(
                    "Success", "Product deleted."
                )
            else:
                messagebox.showwarning(
                    "Not found", "Product ID not found."
                )

        except ValueError:
            messagebox.showerror(
                "Invalid ID", "Enter a valid product ID."
            )

    # ---------------- RECORD SALE ----------------

    def record_sale(self):

        product_id = ctk.CTkInputDialog(
            text="Enter product ID:",
            title="Record Sale"
        ).get_input()

        if not product_id:
            return

        try:
            product_id = int(product_id)
            quantity_sold = int(
                ctk.CTkInputDialog(
                    text="Enter quantity sold:",
                    title="Record Sale"
                ).get_input()
            )

            if quantity_sold <= 0:
                raise ValueError

            connection = connect_database()
            cursor = connection.cursor()

            cursor.execute(
                "SELECT name, price, quantity FROM products WHERE id = ?",
                (product_id,)
            )

            product = cursor.fetchone()

            if not product:
                connection.close()
                messagebox.showerror(
                    "Not found", "Product not found."
                )
                return

            name, price, available = product

            if quantity_sold > available:
                connection.close()
                messagebox.showwarning(
                    "Insufficient stock",
                    f"Only {available} units available."
                )
                return

            total = price * quantity_sold

            cursor.execute("""
                UPDATE products
                SET quantity = quantity - ?
                WHERE id = ?
            """, (quantity_sold, product_id))

            cursor.execute("""
                INSERT INTO sales
                (product_id, product_name, quantity,
                 unit_price, total, sale_date)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                product_id,
                name,
                quantity_sold,
                price,
                total,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))

            connection.commit()
            connection.close()

            self.refresh_all()

            messagebox.showinfo(
                "Sale recorded",
                f"Product: {name}\n"
                f"Quantity: {quantity_sold}\n"
                f"Total: KSh {total:,.2f}"
            )

        except (ValueError, TypeError):
            messagebox.showerror(
                "Invalid input",
                "Enter a valid product ID and quantity."
            )

    # ---------------- SALES REPORT ----------------

    def sales_report(self):

        connection = connect_database()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*), COALESCE(SUM(total), 0),
                   COALESCE(SUM(quantity), 0)
            FROM sales
        """)

        count, revenue, units = cursor.fetchone()

        cursor.execute("""
            SELECT product_name, SUM(quantity), SUM(total)
            FROM sales
            GROUP BY product_name
            ORDER BY SUM(total) DESC
        """)

        records = cursor.fetchall()
        connection.close()

        report = (
            f"TOTAL TRANSACTIONS: {count}\n"
            f"UNITS SOLD: {units}\n"
            f"TOTAL REVENUE: KSh {revenue:,.2f}\n\n"
            "PRODUCT SALES:\n"
        )

        for name, quantity, total in records:
            report += (
                f"\n{name}: {quantity} units "
                f"= KSh {total:,.2f}"
            )

        report_window = ctk.CTkToplevel(self)
        report_window.title("Sales Report")
        report_window.geometry("550x450")

        ctk.CTkLabel(
            report_window,
            text="SALES REPORT",
            font=("Arial", 22, "bold")
        ).pack(pady=20)

        ctk.CTkTextbox(
            report_window,
            width=480,
            height=330
        ).pack(padx=20, pady=10, fill="both", expand=True)

        textbox = report_window.winfo_children()[-1]
        textbox.insert("1.0", report)
        textbox.configure(state="disabled")

    # ---------------- DASHBOARD ----------------

    def update_dashboard(self):

        connection = connect_database()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*), COALESCE(SUM(quantity), 0),
                   COALESCE(SUM(price * quantity), 0)
            FROM products
        """)

        products, units, value = cursor.fetchone()

        cursor.execute("SELECT COALESCE(SUM(total), 0) FROM sales")
        revenue = cursor.fetchone()[0]

        connection.close()

        self.products_stat.configure(
            text=f"Products: {products}"
        )

        self.stock_stat.configure(
            text=f"Stock units: {units}"
        )

        self.value_stat.configure(
            text=f"Stock value: KSh {value:,.2f}"
        )

        self.sales_stat.configure(
            text=f"Total sales: KSh {revenue:,.2f}"
        )

    # ---------------- UTILITIES ----------------

    def clear_inputs(self):

        self.name_entry.delete(0, "end")
        self.category_entry.delete(0, "end")
        self.price_entry.delete(0, "end")
        self.quantity_entry.delete(0, "end")

    def refresh_all(self):

        self.load_products()
        self.update_dashboard()


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    app = InventoryManager()
    app.mainloop()