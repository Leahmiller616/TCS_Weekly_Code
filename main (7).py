import time, random 

Start = input("Hello, welcome! Please type your name: ")

score = 0

questions = ["what is the longest word in the dictionary?",
"There's a woman on a boat, in a lake wearing a red coat. I've told you her name, what is it?",
"What is the official national animal of Scotland?",
"In Switzerland, what common household pet is illegal to own just one of?",
"What is the fear of long words ironically called?",
"What is the name for the plastic or metal tube found on the ends of shoelaces?",
"What is the only U.S. state that can be typed using only one row of a standard QWERTY keyboard?",
"What is the only food that never spoils?"]


answers = ["pneumonoultramicroscopicsilicovolcanoconisis",
"There",
"Unicorn",
"guinea pig",
"Hippopotomonstrosesquippedaliophobia",
"aglet",
"alaska",
"honey"]
for question in range(8):
    print(questions[question])
    answer = input("What do you think is the answer:")
    print("")
    if answer.lower() == answers[question].lower():
        score = score + 1
        
print("Congratulations",Start, "your score is", score)
    



    
    