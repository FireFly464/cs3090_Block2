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
        print("has caps")

    if x in string.ascii_lowercase:
        lowercaseCount = lowercaseCount + 1
        print("has caps")

    if x in string.punctuation:
        specialChar = specialChar + 1

        print("Special char hit")

    if x in string.digits:
        number = number + 1

        print("number found")

if len(inputPass) >= 8:
    print("pass long enough")
    securityScore = securityScore + 1

if(capCount >= 1):
    securityScore = securityScore + 1

if(lowercaseCount >= 1):
    securityScore = securityScore + 1

if(specialChar >= 1):
    securityScore = securityScore + 1

if(number >= 1):
    securityScore = securityScore + 1


print(securityScore)

