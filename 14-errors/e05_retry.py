while True:
    try:
        n = int(input())
        if n < 0 :         
            print("The number must be positive")
            continue    
        break
    except ValueError:
        print("Try again")
print(n)