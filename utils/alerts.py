from models.product import get_low_stock

def check_low_stock():
    items = get_low_stock()
    if items:
        print("⚠️  LOW STOCK ALERT:")
        for item in items:
            print(f"  - {item['name']}: only {item['quantity']} left!")
    return items