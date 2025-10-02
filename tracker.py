import csv
import os
from datetime import datetime, timedelta

INVENTORY_FILE = 'inventory.csv'

def load_inventory():
    if not os.path.exists(INVENTORY_FILE):
        with open(INVENTORY_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Item', 'Quantity', 'ExpiryDate'])
    with open(INVENTORY_FILE, 'r') as f:
        reader = csv.DictReader(f)
        return list(reader)

def save_inventory(inventory):
    with open(INVENTORY_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['Item', 'Quantity', 'ExpiryDate'])
        writer.writeheader()
        writer.writerows(inventory)

def add_item():
    item = input("Enter item name: ")
    quantity = input("Enter quantity: ")
    expiry = input("Enter expiry date (YYYY-MM-DD): ")
    inventory = load_inventory()
    inventory.append({'Item': item, 'Quantity': quantity, 'ExpiryDate': expiry})
    save_inventory(inventory)
    print(f"{item} added successfully!")

def view_inventory():
    inventory = load_inventory()
    print("\nCurrent Inventory:")
    for item in inventory:
        print(f"{item['Item']} - {item['Quantity']} - Expires on {item['ExpiryDate']}")

def check_expiry():
    inventory = load_inventory()
    today = datetime.today().date()
    print("\nExpiry Alerts:")
    for item in inventory:
        expiry_date = datetime.strptime(item['ExpiryDate'], '%Y-%m-%d').date()
        days_left = (expiry_date - today).days
        if days_left < 0:
            print(f"❌ {item['Item']} expired on {item['ExpiryDate']}")
        elif days_left <= 3:
            print(f"⚠️ {item['Item']} expires in {days_left} day(s) on {item['ExpiryDate']}")

def main():
    while True:
        print("\nSmart Grocery Expiry Tracker")
        print("1. Add Item")
        print("2. View Inventory")
        print("3. Check Expiry")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == '1':
            add_item()
        elif choice == '2':
            view_inventory()
        elif choice == '3':
            check_expiry()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
