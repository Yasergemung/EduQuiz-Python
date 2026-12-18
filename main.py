
import json
import os
from datetime import datetime

QUESTIONS_FILE = "questions.json"
RESULTS_FILE = "results.json"


def load_questions():
    try:
        with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Error: Could not load questions.")
        return []


def load_results():
    if not os.path.exists(RESULTS_FILE):
        return []

    try:
        with open(RESULTS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_result(result):
    results = load_results()
    results.append(result)

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)


def start_quiz():
    questions = load_questions()

    if not questions:
        print("No questions available.")
        return

    name = input("\nEnter your name: ").strip()

    if not name:
        print("Please enter a valid name.")
        return

    score = 0

    print("\nWelcome to EduQuiz!")
    print("=" * 35)

    for number, question in enumerate(questions, start=1):
        print(f"\nQuestion {number}: {question['question']}")

        for index, option in enumerate(question["options"], start=1):
            print(f"{index}. {option}")

        while True:
            answer = input("Your answer (1-4): ").strip()

            if answer in ["1", "2", "3", "4"]:
                break

            print("Please enter a number from 1 to 4.")

        if int(answer) - 1 == question["answer"]:
            print("Correct answer!")
            score += 1
        else:
            correct = question["options"][question["answer"]]
            print(f"Incorrect. Correct answer: {correct}")

    total = len(questions)
    percentage = (score / total) * 100

    print("\n" + "=" * 35)
    print("QUIZ RESULTS")
    print("=" * 35)
    print(f"Student: {name}")
    print(f"Score: {score}/{total}")
    print(f"Percentage: {percentage:.1f}%")

    if percentage >= 80:
        print("Excellent work!")
    elif percentage >= 50:
        print("Good effort! Keep learning.")
    else:
        print("Keep practicing. You can improve!")

    result = {
        "name": name,
        "score": score,
        "total": total,
        "percentage": round(percentage, 2),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    save_result(result)
    print("\nYour result has been saved!")


def show_history():
    results = load_results()

    print("\n===== QUIZ HISTORY =====")

    if not results:
        print("No previous results found.")
        return

    for result in results:
        print(
            f"{result['name']} | "
            f"{result['score']}/{result['total']} | "
            f"{result['percentage']}% | "
            f"{result['date']}"
        )


def main():
    while True:
        print("\n" + "=" * 35)
        print("       EDUQUIZ - LEARN & GROW")
        print("=" * 35)
        print("1. Start a new quiz")
        print("2. View previous results")
        print("3. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            start_quiz()
        elif choice == "2":
            show_history()
        elif choice == "3":
            print("Thank you for using EduQuiz!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
