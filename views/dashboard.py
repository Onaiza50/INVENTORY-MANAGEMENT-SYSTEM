import tkinter as tk
from tkinter import messagebox
from models.product import get_low_stock
from utils.auth import require_password


def show_dashboard():

    root = tk.Tk()
    root.title("Inventory Management System")
    root.geometry("1200x700")
    root.configure(bg="#F8FAFC")
    root.resizable(False, False)

    # ==========================
    # COLORS
    # ==========================

    BG = "#F8FAFC"
    SIDEBAR = "#1E293B"
    PRIMARY = "#2563EB"
    WHITE = "#FFFFFF"
    TEXT_DARK = "#0F172A"
    TEXT_LIGHT = "#94A3B8"

    # ==========================
    # PAGE OPENING
    # ==========================

    def open_page(name):

        def launch():
            try:
                if name == "Products":
                    from views.products_view import open_products
                    open_products(root)

                elif name == "Suppliers":
                    from views.suppliers_view import open_suppliers
                    open_suppliers(root)

                elif name == "Record Sale":
                    from views.sales_view import open_sales_view
                    open_sales_view(root)

                elif name == "Sales Report":
                    from views.sales_report_view import open_sales_report
                    open_sales_report(root)

            except Exception as e:
                messagebox.showerror("Error", str(e))

        require_password(root, name, launch)

    # ==========================
    # HEADER
    # ==========================

    header = tk.Frame(root, bg=WHITE, height=80)
    header.pack(fill="x")

    tk.Label(
        header,
        text="Inventory Management System",
        font=("Segoe UI", 24, "bold"),
        bg=WHITE,
        fg=TEXT_DARK
    ).pack(side="left", padx=30, pady=20)

    tk.Label(
        header,
        text="Dashboard",
        font=("Segoe UI", 12),
        bg=WHITE,
        fg=TEXT_LIGHT
    ).pack(side="right", padx=30)

    # ==========================
    # MAIN FRAME
    # ==========================

    main = tk.Frame(root, bg=BG)
    main.pack(fill="both", expand=True)

    # ==========================
    # SIDEBAR
    # ==========================

    sidebar = tk.Frame(main, bg=SIDEBAR, width=240)
    sidebar.pack(side="left", fill="y")

    tk.Label(
        sidebar,
        text="MENU",
        bg=SIDEBAR,
        fg="white",
        font=("Segoe UI", 18, "bold")
    ).pack(pady=30)

    def hover_enter(e):
        e.widget["bg"] = PRIMARY

    def hover_leave(e):
        e.widget["bg"] = SIDEBAR

    menu_items = [
        ("📦 Products", "Products"),
        ("🚚 Suppliers", "Suppliers"),
        ("💰 Record Sale", "Record Sale"),
        ("📊 Sales Report", "Sales Report")
    ]

    for text, page in menu_items:
        btn = tk.Button(
            sidebar,
            text=text,
            font=("Segoe UI", 12, "bold"),
            bg=SIDEBAR,
            fg="white",
            activebackground=PRIMARY,
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=25,
            pady=15,
            anchor="w",
            cursor="hand2",
            command=lambda p=page: open_page(p)
        )

        btn.pack(fill="x", pady=3)
        btn.bind("<Enter>", hover_enter)
        btn.bind("<Leave>", hover_leave)

    # ==========================
    # CONTENT
    # ==========================

    content = tk.Frame(main, bg=BG)
    content.pack(side="right", fill="both", expand=True)

    tk.Label(
        content,
        text="Dashboard",
        font=("Segoe UI", 26, "bold"),
        bg=BG,
        fg=TEXT_DARK
    ).pack(pady=(40, 5))

    tk.Label(
        content,
        text="Manage inventory, suppliers and sales efficiently",
        font=("Segoe UI", 11),
        bg=BG,
        fg=TEXT_LIGHT
    ).pack()

    # ==========================
    # LOW STOCK ALERT
    # ==========================

    try:
        low_items = get_low_stock()

        if low_items:
            alert = "Low Stock Items: " + ", ".join(
                item["name"] for item in low_items
            )

            tk.Label(
                content,
                text=alert,
                bg="#FEE2E2",
                fg="#B91C1C",
                font=("Segoe UI", 11, "bold"),
                padx=20,
                pady=10
            ).pack(pady=20)

    except Exception as e:
        tk.Label(
            content,
            text=f"Database Error: {e}",
            fg="red",
            bg=BG
        ).pack()

    # ==========================
    # DASHBOARD CARDS
    # ==========================

    cards_frame = tk.Frame(content, bg=BG)
    cards_frame.pack(pady=40)

    cards = [
        ("📦", "Products", "Products"),
        ("🚚", "Suppliers", "Suppliers"),
        ("💰", "Sales", "Record Sale"),
        ("📊", "Reports", "Sales Report")
    ]

    def card_enter(event):
        event.widget.config(
            highlightbackground=PRIMARY,
            highlightthickness=2
        )

    def card_leave(event):
        event.widget.config(
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

    for i, (icon, title, page_name) in enumerate(cards):

        card = tk.Frame(
            cards_frame,
            bg=WHITE,
            width=210,
            height=160,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
            cursor="hand2"
        )

        card.grid(row=0, column=i, padx=15)
        card.grid_propagate(False)

        card.bind("<Enter>", card_enter)
        card.bind("<Leave>", card_leave)
        card.bind("<Button-1>", lambda e, p=page_name: open_page(p))

        icon_label = tk.Label(card, text=icon, font=("Segoe UI Emoji", 30), bg=WHITE)
        icon_label.pack(pady=(25, 10))

        title_label = tk.Label(card, text=title, font=("Segoe UI", 14, "bold"),
                               bg=WHITE, fg=TEXT_DARK)
        title_label.pack()

        details_label = tk.Label(card, text="View Details",
                                 font=("Segoe UI", 10),
                                 bg=WHITE, fg=TEXT_LIGHT)
        details_label.pack()

        for widget in [icon_label, title_label, details_label]:

            widget.bind("<Button-1>", lambda e, p=page_name: open_page(p))
            widget.bind("<Enter>", lambda e, c=card: c.config(
                highlightbackground=PRIMARY,
                highlightthickness=2
            ))
            widget.bind("<Leave>", lambda e, c=card: c.config(
                highlightbackground="#E2E8F0",
                highlightthickness=1
            ))

    # ==========================
    # FOOTER
    # ==========================

    footer = tk.Frame(root, bg=WHITE, height=40)
    footer.pack(fill="x")

    tk.Label(
        footer,
        text="© 2026 Inventory Management System",
        font=("Segoe UI", 9),
        bg=WHITE,
        fg=TEXT_LIGHT
    ).pack(pady=10)

    root.mainloop()