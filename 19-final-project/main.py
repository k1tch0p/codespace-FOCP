
def total(expenses):
    return sum(expenses)


def main():
    expenses = []

    while True:
        choice = input("1 add, 2 total, 0 exit: ")

        if choice == "1":
            cents = int(input("Cents: "))
            expenses.append(cents)

        elif choice == "2":
            print(total(expenses))

        elif choice == "0":
            break

        else:
            print("Unknown option")


if __name__ == "__main__":
    main()
