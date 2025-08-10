def factorial(n):
    if (n < 2):
        return 1
    else:
        return n * factorial(n - 1)
n = int(input("Please input a number: "))
print("Factorial of "+ str(n) + " is: " + str(factorial(n)))




import math
def math_operations():
    a = int(input("Enter a number: "))
    print("Square root: " + str(math.sqrt(a)))
    print("Logarithm: " + str(math.log(a)))
    print("Sine: " + str(math.sin(math.radians(a))))

math_operations()