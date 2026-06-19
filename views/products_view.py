import tkinter as tk
from tkinter import ttk, messagebox
from models.product import get_all_products, add_product, delete_product, update_product
from models.supplier import get_all_suppliers

def open_products(root):
    win = tk.Toplevel(root)
    win.title("Products")
    win.geometry("950x550")
    win.configure(bg="#f0f0f0")

    tk.Label(win, text="Product Management", font=("Arial", 16, "bold"),
             bg="#f0f0f0").pack(pady=10)

    # ── Table ──
    cols = ("ID", "Name", "Category", "Quantity", "Price", "Threshold", "Supplier")
    tree = ttk.Treeview(win, columns=cols, show="headings", height=10)
    for c in cols:
        tree.heading(c, text=c)
        tree.column(c, width=120)
    tree.pack(pady=10, padx=10, fill="both", expand=True)

    def load():
        tree.delete(*tree.get_children())
        for p in get_all_products():
            tree.insert("", "end", values=(
                p["id"], p["name"], p["category"],
                p["quantity"], p["price"],
                p["low_stock_threshold"], p.get("supplier_name", "N/A")
            ))
    load()

    # ── Form ──
    form = tk.Frame(win, bg="#f0f0f0")
    form.pack(pady=5)

    labels = ["Name", "Category", "Quantity", "Price", "Min Stock"]
    entries = {}
    for i, l in enumerate(labels):
        tk.Label(form, text=l, bg="#f0f0f0").grid(row=0, column=i*2, padx=5)
        e = tk.Entry(form, width=10)
        e.grid(row=0, column=i*2+1, padx=5)
        entries[l] = e

    # Supplier dropdown
    tk.Label(form, text="Supplier", bg="#f0f0f0").grid(row=0, column=10, padx=5)
    suppliers = get_all_suppliers()
    sup_names = [s["name"] for s in suppliers]
    sup_var = tk.StringVar()
    sup_menu = ttk.Combobox(form, textvariable=sup_var, values=sup_names, width=10)
    sup_menu.grid(row=0, column=11, padx=5)

    # Hidden field to track editing
    editing_id = [None]  # list so it's mutable inside nested functions

    def clear_form():
        for e in entries.values():
            e.delete(0, tk.END)
        sup_var.set("")
        editing_id[0] = None
        add_btn.config(text="➕ Add Product", bg="#4CAF50")

    # ── When row is clicked, fill form for editing ──
    def on_row_click(event):
        selected = tree.selection()
        if not selected:
            return
        values = tree.item(selected[0])["values"]
        # values = (ID, Name, Category, Quantity, Price, Threshold, Supplier)
        editing_id[0] = values[0]

        entries["Name"].delete(0, tk.END)
        entries["Name"].insert(0, values[1])

        entries["Category"].delete(0, tk.END)
        entries["Category"].insert(0, values[2])

        entries["Quantity"].delete(0, tk.END)
        entries["Quantity"].insert(0, values[3])

        entries["Price"].delete(0, tk.END)
        entries["Price"].insert(0, values[4])

        entries["Min Stock"].delete(0, tk.END)
        entries["Min Stock"].insert(0, values[5])

        sup_var.set(values[6] if values[6] != "N/A" else "")

        # Change button to show "Update"
        add_btn.config(text="✏️ Update Product", bg="#FF9800")

    tree.bind("<ButtonRelease-1>", on_row_click)

    def save_product():
        try:
            sup_id = next((s["id"] for s in suppliers if s["name"] == sup_var.get()), None)

            if editing_id[0] is not None:
                # ── UPDATE existing product ──
                update_product(
                    editing_id[0],
                    entries["Name"].get(),
                    entries["Category"].get(),
                    int(entries["Quantity"].get()),
                    float(entries["Price"].get()),
                    int(entries["Min Stock"].get())
                )
                messagebox.showinfo("Success", "✅ Product updated successfully!")
            else:
                # ── ADD new product ──
                if not sup_id:
                    messagebox.showwarning("Missing", "Please select a supplier!")
                    return
                add_product(
                    entries["Name"].get(),
                    entries["Category"].get(),
                    int(entries["Quantity"].get()),
                    float(entries["Price"].get()),
                    int(entries["Min Stock"].get()),
                    sup_id
                )
                messagebox.showinfo("Success", "✅ Product added successfully!")

            clear_form()
            load()

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for Quantity, Price, Min Stock!")
        except Exception as ex:
            messagebox.showerror("Error", str(ex))

    def delete():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Select", "Please select a product to delete!")
            return
        pid = tree.item(selected[0])["values"][0]
        confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this product?")
        if confirm:
            delete_product(pid)
            clear_form()
            load()
            messagebox.showinfo("Deleted", "🗑 Product deleted successfully!")

    # ── Buttons ──
    btn_frame = tk.Frame(win, bg="#f0f0f0")
    btn_frame.pack(pady=5)

    add_btn = tk.Button(btn_frame, text="➕ Add Product", bg="#4CAF50", fg="white",
                        font=("Arial", 11, "bold"), relief="flat", cursor="hand2",
                        command=save_product)
    add_btn.grid(row=0, column=0, padx=10)

    tk.Button(btn_frame, text="🗑 Delete Selected", bg="#f44336", fg="white",
              font=("Arial", 11, "bold"), relief="flat", cursor="hand2",
              command=delete).grid(row=0, column=1, padx=10)

    tk.Button(btn_frame, text="✖ Clear Form", bg="#9E9E9E", fg="white",
              font=("Arial", 11, "bold"), relief="flat", cursor="hand2",
              command=clear_form).grid(row=0, column=2, padx=10)