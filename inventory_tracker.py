def main():
    print("----- Inventory Tracker -----")
    inventory = {}


    while True:
        print("===== Choose an option from the menu =====")
        print("1. Add Item to inventory")
        print("2. Rmove Item from the inventory")
        print("3. View inventory")
        print("4. Exit")

        choice = input("Enter your choice :").strip()

        if choice == "1":
            item = input("Enter the item you want to add :").strip().lower()
            quantity = int(input("Enter the quantity of the item :").strip())
            # If item is already in Inventory, update the quantity, else add the item to the inventory
            if item in inventory:
                inventory[item] += quantity
                print(f"Updated {item} new quantity to {inventory[item]}.")
            else:
                inventory.update({item: quantity})
                print(f"{item} added in the inventory.")
            
        elif choice == "2":
            if len(inventory) == 0:
                print("There is no item in the inventory to remove")
            else:
                item = input("Enter the item you want to remove :").strip().lower()
                quantity = int(input("Enter the quantity of the item :").strip())

                if item in inventory and inventory[item] > quantity:
                    inventory[item] -= quantity
                    print(f"Updated {item} new quantity to {inventory[item]}.")
                elif item in inventory and inventory[item] <= quantity:
                    del  inventory[item]
                    print(f"{item} has been removed from the inventory")
                else:
                    print(f"{item} is not in the inventory. Please check the spelling and try again")

        elif choice == "3":
            if len(inventory) == 0:
                print("There is no item in the inventory")
            else:
                print("----- Your inventory -----")
                for item, quantity in inventory.items():
                    print(f"{item} : {quantity}")

        elif choice == "4":
            print("Good Bye")
            break
        else:
            print("Invalid choice. Please choose a valid option from the menu.")

if __name__ == "__main__":
    main()