from db.connection import get_connection

def record_sale(product_id, quantity_sold, unit_price):
    conn = get_connection()
    cursor = conn.cursor()
    total = quantity_sold * unit_price
    cursor.execute("""
        INSERT INTO sales (product_id, quantity_sold, total_amount)
        VALUES (%s, %s, %s)
    """, (product_id, quantity_sold, total))
    cursor.execute("""
        UPDATE products SET quantity = quantity - %s WHERE id=%s
    """, (quantity_sold, product_id))
    conn.commit()
    conn.close()

def get_sales_report():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT s.id, p.name as product, s.quantity_sold,
               s.total_amount, s.sale_date
        FROM sales s JOIN products p ON s.product_id = p.id
        ORDER BY s.sale_date DESC
    """)
    data = cursor.fetchall()
    conn.close()
    return data