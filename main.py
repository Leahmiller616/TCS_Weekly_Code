'''
name = input("pls enter name")

for peanut in name:
    print(peanut)
'''
    
'''
word = input("enter word that 7 letters loooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooong")
vowels = ["a", "e", "i", "o","u"]
for letter in word:
    
    if letter in vowels:
        print (letter)
'''
        
'''     
word = input("enter word that 7 letters loooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooong")
vowels = ["a", "e", "i", "o","u"]
for letter in word:
    
    if letter not in vowels:
        print (letter)
        
'''
        
mixup = input("ple enter number and vowel")
countOfVowel = 0

countOfNums = 0
vowels = ["a", "e", "i", "o","u"]
nums = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
for digit in mixup:
        
    if digit in nums:
        countOfVowel = countOfVowel + 1
        print (digit)
    if digit in vowels:
        countOfNums = countOfNums + 1
        print (digit)
print("TotalVowels: " , countOfVowel)
print("TotalNums: ", countOfNums)

