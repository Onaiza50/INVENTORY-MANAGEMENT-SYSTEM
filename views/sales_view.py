import tkinter as tk
from tkinter import ttk, messagebox
from models.product import get_all_products
from models.sale import record_sale

def open_sales_view(root):
    win = tk.Toplevel(root)
    win.title("Record Sale")
    win.geometry("400x350")
    win.configure(bg="#f0f0f0")

    tk.Label(win, text="Record a Sale", font=("Arial", 16, "bold"),
             bg="#f0f0f0").pack(pady=15)

    form = tk.Frame(win, bg="#f0f0f0")
    form.pack(pady=10)

    products = get_all_products()

    # Product dropdown — shows name + available stock
    tk.Label(form, text="Product:", bg="#f0f0f0",
             font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=10, sticky="e")

    prod_var = tk.StringVar()
    prod_names = [f"{p['id']} - {p['name']} (Stock: {p['quantity']})" for p in products]
    prod_menu = ttk.Combobox(form, textvariable=prod_var, values=prod_names, width=28, state="readonly")
    prod_menu.grid(row=0, column=1, pady=10)

    # Auto-show price and available stock when product selected
    tk.Label(form, text="Unit Price:", bg="#f0f0f0",
             font=("Arial", 11)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
    price_label = tk.Label(form, text="—", bg="#f0f0f0",
                           font=("Arial", 11, "bold"), fg="#2196F3")
    price_label.grid(row=1, column=1, sticky="w", padx=5)

    tk.Label(form, text="Available:", bg="#f0f0f0",
             font=("Arial", 11)).grid(row=2, column=0, padx=10, pady=10, sticky="e")
    avail_label = tk.Label(form, text="—", bg="#f0f0f0",
                           font=("Arial", 11, "bold"), fg="#4CAF50")
    avail_label.grid(row=2, column=1, sticky="w", padx=5)

    def on_product_select(event):
        try:
            prod_id = int(prod_var.get().split(" - ")[0])
            prod = next(p for p in products if p["id"] == prod_id)
            price_label.config(text=f"Rs {prod['price']}")
            avail_label.config(text=str(prod["quantity"]))
        except:
            pass

    prod_menu.bind("<<ComboboxSelected>>", on_product_select)

    # Quantity entry
    tk.Label(form, text="Quantity:", bg="#f0f0f0",
             font=("Arial", 11)).grid(row=3, column=0, padx=10, pady=10, sticky="e")
    qty_entry = tk.Entry(form, width=30, font=("Arial", 11))
    qty_entry.grid(row=3, column=1, pady=10)

    def submit():
        try:
            if not prod_var.get():
                messagebox.showwarning("Missing", "Please select a product!")
                return

            prod_id = int(prod_var.get().split(" - ")[0])
            prod = next(p for p in products if p["id"] == prod_id)

            qty = int(qty_entry.get())

            if qty <= 0:
                messagebox.showwarning("Invalid", "Quantity must be greater than 0!")
                return

            if qty > prod["quantity"]:
                messagebox.showerror("Out of Stock",
                    f"Only {prod['quantity']} units available for {prod['name']}!")
                return

            record_sale(prod_id, qty, float(prod["price"]))
            messagebox.showinfo("Success",
                f"✅ Sale recorded!\n{qty} x {prod['name']} @ Rs {prod['price']}")
            win.destroy()

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for quantity!")
        except Exception as ex:
            messagebox.showerror("Error", str(ex))

    tk.Button(win, text="✅ Record Sale", bg="#FF9800", fg="white",
              font=("Arial", 12, "bold"), relief="flat", cursor="hand2",
              command=submit).pack(pady=20)