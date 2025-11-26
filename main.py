import datetime

# Load Menu from file
def load_menu():
    menu = {}
    try:
        with open("menu.txt", "r") as file:
            for line in file:
                item, price = line.strip().split(",")
                menu[item] = int(price)
    except FileNotFoundError:
        pass
    return menu

# Save Menu
def save_menu(menu):
    with open("menu.txt", "w") as file:
        for item, price in menu.items():
            file.write(f"{item},{price}\n")

# Show Menu
def show_menu(menu):
    print("\n------ Restaurant Menu ------")
    for item, price in menu.items():
        print(f"{item.capitalize():15} ₹{price}")
    print("-----------------------------\n")

# Take Order
def take_order(menu):
    order = {}
    show_menu(menu)
    
    while True:
        item = input("Enter item name (or 'done'): ").lower()
        if item == "done":
            break
        if item in menu:
            qty = int(input(f"Enter quantity for {item}: "))
            order[item] = qty
        else:
            print("❌ Item not found!")
    
    return order

# Bill Calculation
def generate_bill(order, menu):
    print("\n------ BILL RECEIPT ------")
    total = 0
    for item, qty in order.items():
        price = menu[item] * qty
        total += price
        print(f"{item.capitalize()} x {qty} = ₹{price}")
    
    gst = total * 0.05
    final_amount = total + gst
    
    print("---------------------------")
    print(f"Subtotal: ₹{total}")
    print(f"GST (5%): ₹{gst:.2f}")
    print(f"Total: ₹{final_amount:.2f}")
    print("---------------------------")

    # Save order history
    with open("orders.txt", "a") as file:
        file.write(f"{datetime.datetime.now()} | {order} | Total = ₹{final_amount:.2f}\n")

    print("✔ Order saved!\n")

# Admin Panel
def admin_panel(menu):
    password = input("Enter Admin Password: ")
    
    if password != "admin123":
        print("❌ Wrong password!")
        return

    while True:
        print("\n------- ADMIN PANEL -------")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. Update Price")
        print("4. View Menu")
        print("5. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            item = input("Enter item name: ").lower()
            price = int(input("Enter price: "))
            menu[item] = price
            save_menu(menu)
            print("✔ Item added!")

        elif choice == "2":
            item = input("Enter item to remove: ").lower()
            if item in menu:
                del menu[item]
                save_menu(menu)
                print("✔ Item deleted!")
            else:
                print("❌ Item not found!")

        elif choice == "3":
            item = input("Enter item to update: ").lower()
            if item in menu:
                price = int(input("Enter new price: "))
                menu[item] = price
                save_menu(menu)
                print("✔ Price updated!")
            else:
                print("❌ Item not found!")

        elif choice == "4":
            show_menu(menu)

        elif choice == "5":
            break
        else:
            print("❌ Invalid Input!")

# Main Program
def main():
    menu = load_menu()
    
    while True:
        print("\n===== RESTAURANT MANAGEMENT SYSTEM =====")
        print("1. Show Menu")
        print("2. Take Order")
        print("3. Admin Login")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_menu(menu)
        elif choice == "2":
            order = take_order(menu)
            if order:
                generate_bill(order, menu)
        elif choice == "3":
            admin_panel(menu)
        elif choice == "4":
            print("Thank you! Visit again 😊")
            break
        else:
            print("❌ Invalid choice!")

main()

