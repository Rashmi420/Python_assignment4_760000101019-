# Assignment 4 - Question 17
def factorial(n):
    result=1
    for i in range(1,n+1): result*=i
    return result
n=int(input("Non-negative integer: "))
print("Factorial:",factorial(n) if n>=0 else "Invalid input")
