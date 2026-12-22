
def total(expenses):
    return sum(expenses)


def amount(text):
    try:
        value = int(text)
    except ValueError:
        return None

    return value if value > 0 else None


def load(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            expenses = []
            for line in file:
                if line.strip():
                    value = int(line.strip())
                    if value <= 0:
                        raise ValueError("Invalid expense amount")
                    expenses.append(value)
            return expenses
    except FileNotFoundError:
        return []


def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for value in expenses:
            file.write(f"{value}\n")


def main():
    try:
        expenses = load("expenses.txt")
    except ValueError:
        print("Error: Expenses file is corrupted. No changes made.")
        return

    while True:
        choice = input("1 add, 2 total, 0 exit: ")

        if choice == "1":
            result = amount(input("Cents: "))

            if result is None:
                print("Invalid amount")
            else:
                expenses.append(result)

                try:
                    save("expenses.txt", expenses)
                except OSError:
                    expenses.pop()
                    print("Error saving expense")

        elif choice == "2":
            print(total(expenses))

        elif choice == "0":
            break

        else:
            print("Unknown option")


if __name__ == "__main__":
    main()

# Demonstration test code 2
#
# for text in ["abc", "0", "250"]:
#     print(amount(text), end =" ")