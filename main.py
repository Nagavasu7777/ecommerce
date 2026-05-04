from admin import add_product
from user import view_product, place_order

while True:
    print("\n===== E-COMMERCE SYSTEM =====")
    print("1. Admin")
    print("2. User")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("\n--- ADMIN ---")
        print("1. Add Product")

        ch = input("Enter choice: ")
        if ch == "1":
            add_product()

    elif choice == "2":
        while True:
            print("\n--- USER ---")
            print("1. View Products")
            print("2. Place Order")
            print("3. Back")

            ch = input("Enter choice: ")

            if ch == "1":
                view_product()
            elif ch == "2":
                place_order()
            elif ch == "3":
                break
            else:
                print("Invalid choice")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice")
        