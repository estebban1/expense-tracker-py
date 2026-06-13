def add_expense(expenses):
    name = input("enter expense name: ")
    category = input ("enter expense category: ")
    amount = float (input("enter expense amount: "))

    expense = {
        "name": name,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)

def view_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]
    return total

def get_highest_expense(expenses):
    highest = expenses[0]

    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense
    return highest

def view_expenses(expenses):
    for expense in expenses:
        print("Name", expense["name"])
        print("Category", expense["category"])
        print("Amount", expense["amount"])
        print("-----------")

expenses = []

while True:
    print("1.Add expenses")
    print("2. View total")
    print("3. Highest Expense")
    print("4. View Expenses")
    print("5. Exit")

    choice = input("Choose: ")
    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        total = view_total(expenses)
        print("Total spent", total)
    elif choice == "3":
        highest = get_highest_expense(expenses)
        print("Highest expense:")
        print("Name:", highest["name"])
        print("Category:", highest["category"])
        print("Amount:", highest["amount"])
    elif choice == "4":
        view_expenses(expenses)
    elif choice == "5":
        break
