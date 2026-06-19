from db.connection import get_connection

def add_product(name, category, quantity, price, threshold, supplier_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO products (name, category, quantity, price, low_stock_threshold, supplier_id)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (name, category, quantity, price, threshold, supplier_id))
    conn.commit()
    conn.close()

def get_all_products():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT p.*, s.name as supplier_name 
        FROM products p 
        LEFT JOIN suppliers s ON p.supplier_id = s.id
    """)
    products = cursor.fetchall()
    conn.close()
    return products

def update_product(product_id, name, category, quantity, price, threshold):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE products 
        SET name=%s, category=%s, quantity=%s, price=%s, low_stock_threshold=%s
        WHERE id=%s
    """, (name, category, quantity, price, threshold, product_id))
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id=%s", (product_id,))
    conn.commit()
    conn.close()

def get_low_stock():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM products WHERE quantity <= low_stock_threshold")
    items = cursor.fetchall()
    conn.close()
    return items