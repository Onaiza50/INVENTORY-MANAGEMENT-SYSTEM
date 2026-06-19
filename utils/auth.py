import tkinter as tk
from tkinter import messagebox

def get_password(page_name):
    """Password = lowercase page name (no spaces) + 123"""
    return page_name.lower().replace(" ", "") + "123"

# Passwords will be:
# Products     → products123
# Suppliers    → suppliers123
# Record Sale  → recordsale123
# Sales Report → salesreport123

def require_password(root, page_name, on_success):
    dialog = tk.Toplevel(root)
    dialog.title("Authentication")
    dialog.geometry("300x200")
    dialog.configure(bg="#f0f0f0")
    dialog.resizable(False, False)
    dialog.grab_set()

    # Center the dialog
    dialog.update_idletasks()
    x = root.winfo_x() + (root.winfo_width() // 2) - 150
    y = root.winfo_y() + (root.winfo_height() // 2) - 90
    dialog.geometry(f"+{x}+{y}")

    tk.Label(dialog, text=f"🔒 {page_name}", font=("Arial", 14, "bold"),
             bg="#f0f0f0").pack(pady=10)
    tk.Label(dialog, text="Enter password to access this page",
             font=("Arial", 9), fg="gray", bg="#f0f0f0").pack()

    pwd_entry = tk.Entry(dialog, show="*", font=("Arial", 12), width=22)
    pwd_entry.pack(pady=10)
    pwd_entry.focus()

    def check():
        correct = get_password(page_name)
        if pwd_entry.get() == correct:
            dialog.destroy()
            on_success()
        else:
            messagebox.showerror("Wrong Password",
                f"Incorrect password for {page_name}!", parent=dialog)
            pwd_entry.delete(0, tk.END)

    pwd_entry.bind("<Return>", lambda e: check())

    tk.Button(dialog, text="🔓 Unlock", bg="#2196F3", fg="white",
              font=("Arial", 11, "bold"), relief="flat", cursor="hand2",
              command=check).pack(pady=10)