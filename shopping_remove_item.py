def main():
    print("=====Shopping app=====")
    shopping_list = []

    while True:
        print("===== Choose an option from the menu=====")
        print("1. Add item to shopping list")
        print("2. View shopping list")
        print("3. Remove item from shopping list")
        print("4. Exit")
        choice = input("Enter your choice :").strip()
        if choice == "1":
            item = input("Enter the item you want to add :").strip().lower()
            shopping_list.append(item)
            print(f" {item} added in the list.")
        elif choice == "2":
            if len(shopping_list) == 0:
                print("Your list is empty")
            else:
                for i in range(len(shopping_list)):
                    print(str(i + 1) + "." + shopping_list[i])
        elif choice == "3":
            if len(shopping_list) == 0:
                print("your list is empty. There is nothing to remove")
            else:
                item = input("Enter the item you want to remove :").strip().lower()
                if item in shopping_list:
                    shopping_list.remove(item)
                    print(f"{item} from your list has been removed")
                else:
                    print(f"{item} is not in the list. Please check the spelling and try again")
                    
        elif choice == "4":
            print("Good Bye")
            break
        else:
            print("You have entered wrong option")

if __name__ == "__main__":
    main()