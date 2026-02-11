
def calcfactorial(n):
    if n == 1:
        return n
    else:
        return n * calcfactorial(n-1)

factorial = int(input("Enter a number"))
if factorial == 0:
   print("The factorial of 0 is 1")
elif factorial < 0:
    print("Factorial does not exist")
else:
    result = calcfactorial(factorial)
    print("The factorial of", factorial, "is", result)