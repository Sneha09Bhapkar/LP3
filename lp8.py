def ask_question(prompt):
    while True:
        try:
            score = int(input(f"{prompt} (1-5): "))
            if 1 <= score <= 5:
                return score
            else:
                print("Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def evaluate_performance(scores):
    if all(score >= 4 for score in scores):
        return "Excellent"
    avg_score = sum(scores) / len(scores)
    if avg_score >= 3.5:
        return "Good"
    elif avg_score >= 2.5:
        return "Average"
    else:
        return "Poor"

def performance_chatbot():
    print("👋 Welcome to the Employee Performance Evaluator Bot")
    print("Please rate the employee on the following aspects:")

    punctuality = ask_question("Punctuality")
    work_quality = ask_question("Quality of Work")
    teamwork = ask_question("Teamwork")
    task_completion = ask_question("Task Completion")
    communication = ask_question("Communication Skills")

    scores = [punctuality, work_quality, teamwork, task_completion, communication]
    result = evaluate_performance(scores)

    print(f"\n📝 Final Evaluation: {result}")
    print("Thank you for using the evaluator!")

# Run the chatbot
performance_chatbot()

