import csv
import matplotlib.pyplot as plt # type: ignore

expenses = []
income = 0

# Load expenses from CSV
try:
    with open("expenses.csv", "r", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) == 2:
                try:
                    name = row[0]
                    amount = float(row[1])
                    expenses.append((name, amount))
                except ValueError:
                    pass

except FileNotFoundError:
    pass

while True:
    print("\n====== EXPENSE TRACKER ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Add Income")
    print("4. View Summary")
    print("5. Delete Expense")
    print("6. Show Expense Chart")
    print("7. Exit")

    try:
        n = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a number from 1 to 7.")
        continue

    if n == 1:
        name = input("Enter expense name: ")

        try:
            amount = float(input("Enter expense amount: "))
        except ValueError:
            print("Invalid amount.")
            continue

        expenses.append((name, amount))

        with open("expenses.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, amount])

        print("Expense added successfully!")

    elif n == 2:
        if len(expenses) == 0:
            print("No expenses found.")
        else:
            print("\nExpenses:")
            for i, (name, amount) in enumerate(expenses, start=1):
                print(f"{i}. {name} - ₹{amount}")

    elif n == 3:
        try:
            amount = float(input("Enter income amount: "))
            income += amount
            print("Income added successfully!")
        except ValueError:
            print("Invalid amount.")

    elif n == 4:
        total_expenses = sum(amount for _, amount in expenses)
        balance = income - total_expenses

        print("\n===== SUMMARY =====")
        print(f"Total Income: ₹{income}")
        print(f"Total Expenses: ₹{total_expenses}")
        print(f"Balance: ₹{balance}")

    elif n == 5:
        if len(expenses) == 0:
            print("No expenses to delete.")
        else:
            print("\nExpenses:")
            for i, (name, amount) in enumerate(expenses, start=1):
                print(f"{i}. {name} - ₹{amount}")

            try:
                choice = int(input("Enter expense number to delete: "))
            except ValueError:
                print("Invalid input.")
                continue

            if 1 <= choice <= len(expenses):
                deleted = expenses.pop(choice - 1)

                with open("expenses.csv", "w", newline="") as file:
                    writer = csv.writer(file)

                    for name, amount in expenses:
                        writer.writerow([name, amount])

                print(f"Deleted: {deleted[0]} - ₹{deleted[1]}")
            else:
                print("Invalid expense number.")

    elif n == 6:
        if len(expenses) == 0:
            print("No expenses to display.")
        else:
            names = []
            amounts = []

            for name, amount in expenses:
                names.append(name)
                amounts.append(amount)

            plt.bar(names, amounts)
            plt.title("Expense Tracker")
            plt.xlabel("Expense Name")
            plt.ylabel("Amount")
            plt.show()

    elif n == 7:
        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please try again.")