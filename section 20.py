import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


inventory = {}



# ADD ITEM

def add_item():
    name = input("Enter item name: ")
    qty = int(input("Enter quantity: "))
    price = float(input("Enter price: "))
    category = input("Enter category: ")

    inventory[name] = {
        "quantity": qty,
        "price": price,
        "category": category
    }

    print(" Item added successfully!")



# VIEW INVENTORY

def view_inventory():
    if not inventory:
        print("Inventory is empty!")
        return

    print("\n--- Inventory ---")
    for name, details in inventory.items():
        print(f"{name} | Qty: {details['quantity']} | ₹{details['price']} | {details['category']}")


# SEARCH ITEM

def search_item():
    name = input("Enter item to search: ").lower()

    for item in inventory:
        if item.lower() == name:
            print("✅ Found:", item, inventory[item])
            return

    print(" Item not found")



# UPDATE ITEM

def update_item():
    name = input("Enter item name to update: ")

    if name in inventory:
        qty = int(input("Enter new quantity: "))
        inventory[name]["quantity"] = qty
        print("✅ Updated successfully!")
    else:
        print("❌ Item not found")



def delete_item():
    name = input("Enter item name to delete: ")

    if name in inventory:
        del inventory[name]
        print("✅ Deleted successfully!")
    else:
        print("❌ Item not found")



def save_data():
    with open("inventory.json", "w") as f:
        json.dump(inventory, f)
    print("💾 Data saved!")



# LOAD FROM FILE

def load_data():
    global inventory
    try:
        with open("inventory.json", "r") as f:
            inventory = json.load(f)
        print("📂 Data loaded!")
    except:
        print("No file found!")



def show_summary():
    if not inventory:
        print("No data available!")
        return

    items = []
    values = []
    categories = []

    for name, details in inventory.items():
        total = details["quantity"] * details["price"]
        items.append(name)
        values.append(total)
        categories.append(details["category"])


    arr = np.array(values)
    print("📊 Total Value:", np.sum(arr))
    print("📊 Average Value:", np.mean(arr))


    df = pd.DataFrame({
        "Item": items,
        "Value": values,
        "Category": categories
    })

    print("\nCategory-wise Summary:")
    print(df.groupby("Category")["Value"].sum())


    plt.bar(items, values)
    plt.title("Inventory Value")
    plt.show()


    for i in range(len(items)):
        if values[i] < 100:
            print(f"⚠ Restock {items[i]}")



# MAIN MENU

while True:
    print("\n===== 📦 INVENTORY SYSTEM =====")
    print("1. Add Item")
    print("2. View Inventory")
    print("3. Search Item")
    print("4. Update Item")
    print("5. Delete Item")
    print("6. Save Data")
    print("7. Load Data")
    print("8. View Summary")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_item()
    elif choice == "2":
        view_inventory()
    elif choice == "3":
        search_item()
    elif choice == "4":
        update_item()
    elif choice == "5":
        delete_item()
    elif choice == "6":
        save_data()
    elif choice == "7":
        load_data()
    elif choice == "8":
        show_summary()
    elif choice == "0":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")