expenses = []
while True:
    item = input("what did you buy today? (type done to finish): ")
    if item == "done":
        break
    amount = float(input("how much did you spend on that item? "))
    expenses.append({"item": item, "amount": amount})

print(expenses)

if len(expenses) == 0:
    print("no expenses recorded")
else:
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print("total expenses:", total)

    biggest = expenses[0]
    for expense in expenses:
        if expense["amount"] > biggest["amount"]:
            biggest = expense
    print("biggest expense:", biggest["item"], biggest["amount"])

    with open("expenses.txt", "a") as file:
        for expense in expenses:
            file.write(f"{expense['item']} - {expense['amount']}\n")
    print("Save ho gaya expenses.txt me")