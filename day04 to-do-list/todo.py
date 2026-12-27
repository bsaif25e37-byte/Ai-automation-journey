open("work.txt", "a").close()

print("="*30)
print("Menu")
print("="*30)
print("1. Add work")
print("2. View all work")
print("3. Delete work")
print("4. Exit")
print("="*30)

while True:
    choice = input("Enter your choice (1-4): ")
    if choice == "1":
        work = input("Enter the work to add: ")
        with open("work.txt", "a") as file:
            file.write(work + "\n")
        print("Work added successfully!")
    elif choice == "2":
        print("All work:")
        with open("work.txt", "r") as file:
            for line in file:
                print(line.strip())
    elif choice == "3":
        work_to_delete = input("Enter the work to delete: ")
        with open("work.txt", "r") as file:
            lines = file.readlines()
        with open("work.txt", "w") as file:
            for line in lines:
                if line.strip() != work_to_delete:
                    file.write(line)
        print("Work deleted successfully!")
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")