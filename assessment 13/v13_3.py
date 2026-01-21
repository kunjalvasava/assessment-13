score = 0
print("Quiz Game")
answer = input("Python is interprented language? (yes/no)")
if answer.lower() == "yes":
    score += 1
answer = input("2 + 2 =5? (yes/no) :")
if answer .lower() == "no":
    score += 1
answer = input("Python file extention is .py? (yes/no):")
if answer.lower() == "yes":
    score += 1
print("Your Score :",score,"/  3")    