questions = {
    "Python is a ___ language?": "programming",
    "2 + 2 = ?": "4"
}

score = 0
for q, ans in questions.items():
    user = input(q + " ")
    if user.lower() == ans:
        score += 1

print(f"Score: {score}/{len(questions)}")