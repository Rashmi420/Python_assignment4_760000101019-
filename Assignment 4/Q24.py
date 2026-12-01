# Assignment 4 - Question 24
def vowels(s):
    return sum(ch.lower() in "aeiou" for ch in s)
print("Vowels:",vowels(input("String: ")))
