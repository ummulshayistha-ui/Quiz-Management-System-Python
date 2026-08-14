questions = [
    "What is the full form of CPU?",
    "Which language is used for web development?",
    "Which symbol is used for comments in Python?",
    "What is 5 + 5?",
    "Which keyword is used to define a function in Python?"
]

answers = [
    "central processing unit",
    "html",
    "#",
    "10",
    "def"
]

score = 0

print("===== QUIZ MANAGEMENT SYSTEM =====")

for i in range(len(questions)):
    print("\nQuestion", i + 1)
    print(questions[i])

    answer = input("Your answer: ").lower()

    if answer == answers[i]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("\n===== RESULT =====")
print("Score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100
print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Excellent!")
elif percentage >= 50:
    print("Good!")
else:
    print("Keep practicing!")