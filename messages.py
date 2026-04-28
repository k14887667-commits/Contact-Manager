messages = []

while True:
    print("\n--- Message App ---")
    print("1. Add Message")
    print("2. View Messages")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        title = input("Enter title: ")
        content = input("Enter message: ")
        messages.append({"title": title, "content": content})
        print("Message added!")

    elif choice == "2":
        if not messages:
            print("No messages yet.")
            continue

        print("\nMessages:")
        for i in range(len(messages)):
            print(f"{i + 1}. {messages[i]['title']}")

        num = int(input("Select message number: ")) - 1

        if 0 <= num < len(messages):
            print("\n--- Message ---")
            print("Title:", messages[num]["title"])
            print("Content:", messages[num]["content"])
        else:
            print("Invalid choice.")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")