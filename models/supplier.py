from db.connection import get_connection

def add_supplier(name, contact, email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO suppliers (name, contact, email) VALUES (%s, %s, %s)",
                   (name, contact, email))
    conn.commit()
    conn.close()

def get_all_suppliers():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM suppliers")
    data = cursor.fetchall()
    conn.close()
    return data

def delete_supplier(supplier_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM suppliers WHERE id=%s", (supplier_id,))
    conn.commit()
    conn.close()