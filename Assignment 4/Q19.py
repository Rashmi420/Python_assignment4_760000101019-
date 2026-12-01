# Assignment 4 - Question 19
def palindrome(s):
    s=s.replace(" ","").casefold()
    return s==s[::-1]
s=input("String: ")
print("Palindrome" if palindrome(s) else "Not palindrome")
