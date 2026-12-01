# Assignment 4 - Question 16
def greatest(a,b,c):
    return max(a,b,c)
x=[float(input("Enter number: ")) for _ in range(3)]
print("Greatest:",greatest(*x))
