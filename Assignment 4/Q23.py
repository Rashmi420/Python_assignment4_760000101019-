# Assignment 4 - Question 23
def average(v):
    return sum(v)/len(v)
v=[float(x) for x in input("Numbers: ").split()]
print("Average:",average(v) if v else "Empty list")
