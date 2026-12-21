with open("data/numbers.txt", encoding="utf-8") as file:
    numbers = file.read().strip()    

    total = 0
    for line in numbers.split('\n'):
        n = int(line)
        total = total + n
    print(total)
