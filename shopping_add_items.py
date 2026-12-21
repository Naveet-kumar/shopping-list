def main():
    print("=====Shopping List App=====")
    shopping_list = []

    while True:
        print("----- Select your option-----")
        print("1. Add item to shopping List")
        print("2. View shopping List")
        print("3. Exit")
        choice = input("Enter your choice : ")
        if choice == "1":
            item = input("Enter the item you want to add : ")
            shopping_list.append(item)
            print(f"{item} is added in the list.")
        elif choice == "2":
            if len(shopping_list) == 0:
                print("There is no item in your list.")
            else:
                for i in range(len(shopping_list)):
                    print(str(i + 1) + "." + shopping_list[i])
        elif choice == "3":
            print("Good Bye")
            break
        else:
            print("You have entered wrong option")
if __name__ == "__main__":
    main()