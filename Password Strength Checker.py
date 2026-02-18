import string

inputPass = input()
print(inputPass)
capCount = 0
lowercaseCount = 0
specialChar = 0
number = 0

securityScore = 0

for x in inputPass:
    if x in string.ascii_uppercase:
        capCount = capCount + 1

    if x in string.ascii_lowercase:
        lowercaseCount = lowercaseCount + 1

    if x in string.punctuation:
        specialChar = specialChar + 1


    if x in string.digits:
        number = number + 1


if len(inputPass) < 8:
    print("Password should be 8 characters or more.")

else:

    if(capCount >= 1):
        securityScore = securityScore + 1

    if(lowercaseCount >= 1):
        securityScore = securityScore + 1

    if(specialChar >= 1):
        securityScore = securityScore + 1

    if(number >= 1):
        securityScore = securityScore + 1


    if(securityScore == 4):
        print("Password is strong")

    if(securityScore == 3):
        print("Password is mediocre")

    if(securityScore == 2):
        print("Password is weak")

    if(securityScore == 1):
        print("Password is very weak")

