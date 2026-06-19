import tkinter as tk
from tkinter import ttk, messagebox
from models.supplier import get_all_suppliers, add_supplier, delete_supplier

def open_suppliers(root):
    win = tk.Toplevel(root)
    win.title("Suppliers")
    win.geometry("600x400")

    cols = ("ID", "Name", "Contact", "Email")
    tree = ttk.Treeview(win, columns=cols, show="headings", height=10)
    for c in cols:
        tree.heading(c, text=c)
        tree.column(c, width=130)
    tree.pack(pady=10, padx=10, fill="both", expand=True)

    def load():
        tree.delete(*tree.get_children())
        for s in get_all_suppliers():
            tree.insert("", "end", values=(s["id"], s["name"], s["contact"], s["email"]))
    load()

    form = tk.Frame(win)
    form.pack(pady=5)

    fields = ["Name", "Contact", "Email"]
    entries = {}
    for i, f in enumerate(fields):
        tk.Label(form, text=f).grid(row=0, column=i*2, padx=5)
        e = tk.Entry(form, width=14)
        e.grid(row=0, column=i*2+1, padx=5)
        entries[f] = e

    def add():
        try:
            add_supplier(entries["Name"].get(), entries["Contact"].get(), entries["Email"].get())
            load()
            messagebox.showinfo("Success", "Supplier added!")
        except Exception as ex:
            messagebox.showerror("Error", str(ex))

    def delete():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Select", "Please select a supplier")
            return
        sid = tree.item(selected[0])["values"][0]
        delete_supplier(sid)
        load()

    btn_frame = tk.Frame(win)
    btn_frame.pack(pady=5)
    tk.Button(btn_frame, text="➕ Add Supplier", bg="#2196F3", fg="white",
              command=add).grid(row=0, column=0, padx=10)
    tk.Button(btn_frame, text="🗑 Delete Selected", bg="#f44336", fg="white",
              command=delete).grid(row=0, column=1, padx=10)