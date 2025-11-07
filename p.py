# ### 📦 4. **Inventory Management System**

# Keep a dictionary of products and their stock.
# Allow the user to:

# * Add products
# * Update quantity
# * Delete products
# * Display all products

# *(Concepts: Dictionaries, Loops, CRUD logic)*

# 📦 Inventory Management System

inventory = {}  # product_name : quantity

while True:
    print("\n=== Inventory Management System ===")
    print("1. Add Product")
    print("2. Update Quantity")
    print("3. Delete Product")
    print("4. Display All Products")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        product = input("Enter product name: ").lower()
        if product in inventory:
            print("Product already exists! Use 'Update Quantity' instead.")
        else:
            qty = int(input("Enter quantity: "))
            inventory[product] = qty
            print(f"{product} added with quantity {qty}.")

    elif choice == "2":
        product = input("Enter product name to update: ").lower()
        if product in inventory:
            qty = int(input("Enter new quantity: "))
            inventory[product] = qty
            print(f"{product} updated to quantity {qty}.")
        else:
            print("Product not found!")

    elif choice == "3":
        product = input("Enter product name to delete: ").lower()
        if product in inventory:
            del inventory[product]
            print(f"{product} deleted from inventory.")
        else:
            print("Product not found!")

    elif choice == "4":
        if not inventory:
            print("Inventory is empty.")
        else:
            print("\n--- Current Inventory ---")
            for product, qty in inventory.items():
                print(f"{product.capitalize()} : {qty}")

    elif choice == "5":
        print("Exiting program... 👋")
        break

    else:
        print("Invalid choice! Please enter between 1-5.")
