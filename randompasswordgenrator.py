import random
print("welcome to password generator")
letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
    'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
    'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
    'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
    'U', 'V', 'W', 'X', 'Y', 'Z'
]
numbers=[1,2,3,4,5,6,7,8,9,0]
special_characters = [
    '!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
    '-', '_', '=', '+', '[', ']', '{', '}', '|', '\\',
    ':', ';', '"', "'", '<', '>', ',', '.', '?', '/',
    '`', '~'
]
noletters=int(input("Enter number of letters you need in password"))
nonumbers=int(input("enter number of numbers you need in your password"))
nosymbols=int(input("enter no of symbols you need in your password "))
password = []
for char in range(1,noletters+1):
    password+=random.choice(letters)
for char in range(1,nonumbers+1):
    password+=str(random.choice(numbers))
for char in range(1,nosymbols+1):
    password+=random.choice(special_characters)
random.shuffle(password)
finalpassword=''.join(password)
print(finalpassword)

