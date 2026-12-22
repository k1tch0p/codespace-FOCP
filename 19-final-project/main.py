def total(expenses):
    return sum(expenses)


def load(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return [int(line.strip()) for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for amount in expenses:
            file.write(f"{amount}\n")


def main():
    expenses = load("expenses.txt")

    while True:
        choice = input("1 add, 2 total, 0 exit: ")

        if choice == "1":
            cents = int(input("Cents: "))
            expenses.append(cents)
            save("expenses.txt", expenses)

        elif choice == "2":
            print(total(expenses))

        elif choice == "0":
            break

        else:
            print("Unknown option")


if __name__ == "__main__":
    main()


# Demonstration test code
#
# save("expenses.txt", [100, 250, 50])
# restored = load("expenses.txt")
# print(total(restored))