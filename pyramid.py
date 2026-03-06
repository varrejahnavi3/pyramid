n = int(input("Enter the number of rows for the pyramid: "))
for i in range(1, n + 1):
    for space in range(n - i):
        print(" ", end="")
    for num in range(1, i + 1):
        print(num, end="")
    for num in range(i - 1, 0, -1):
        print(num, end="")
    print()