'''

nameeeee = input("Please enter your name")

numOne = int(input("please enter a number"))

numTwo = int(input("please enter another number"))

numThree = int(input("please enter a third number"))

num = numThree + numTwo + numOne

print(nameeeee, "is", num, "pounds")

for letter in nameeeee:
    print(letter)
    
    '''
'''
word = input("Please enter a word")

numOfE = 0

elist = ["e", "E"]

for letter in word:
    if letter in elist:
        numOfE = numOfE + 1

print("the amount of Es in that word is:", numOfE)

'''
'''
word = input("ple enter word :")

vowelNoE = 0

vowel = ["a", "i", "o", "u"]

for letter in word:
    if letter in vowel:
        vowelNoE = vowelNoE + 1
        
print("the numer of vowels in word, except for e, is:", vowelNoE)
 '''
 
password = input("Please enter a password :")

listUppercase = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

countUpper = 0 

Lowercase = "abcdefghijklmnopqrstuvwxyz"

countLower = 0 

Numbers "1234567890"

for digit in password:
    if digit in listUppercase:
        