def fibonacci():
    a = 0
    b = 1
    n = int(input("Enter the number of terms: "))
    print("Fibonacci sequence:")
    for i in range(n):
        print(a, end=' ')
        a = b
        b = a + b

fibonacci()