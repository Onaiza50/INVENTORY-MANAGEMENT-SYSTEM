import tkinter as tk
from tkinter import ttk
from models.sale import get_sales_report

def open_sales_report(root):
    win = tk.Toplevel(root)
    win.title("Sales Report")
    win.geometry("700x400")

    tk.Label(win, text="Sales Report", font=("Arial", 16, "bold")).pack(pady=10)

    cols = ("ID", "Product", "Qty Sold", "Total (Rs)", "Date")
    tree = ttk.Treeview(win, columns=cols, show="headings", height=14)
    for c in cols:
        tree.heading(c, text=c)
        tree.column(c, width=120)
    tree.pack(padx=10, fill="both", expand=True)

    for sale in get_sales_report():
        tree.insert("", "end", values=(
            sale["id"], sale["product"],
            sale["quantity_sold"], sale["total_amount"],
            sale["sale_date"]
        ))