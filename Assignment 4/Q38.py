# Assignment 4 - Question 38
message="Global message"
def show():
    message="Local message"
    print("Inside:",message)
show()
print("Outside:",message)
