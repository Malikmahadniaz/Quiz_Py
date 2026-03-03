from pathlib import Path
import json
import random

class Quiz:
    def __init__(self, num_questions=5, highscore_file="highscores.json"):
        self.questions = []              # List of all questions
        self.selected_questions = []     # Questions for this quiz
        self.num_questions = num_questions
        self.score = 0
        self.highscore_file = Path(highscore_file)
        self.highscore = 0

    # Load questions from JSON
    def load_questions(self, file_path):
        if not Path(file_path).exists():
            print(f"Error: {file_path} not found.")
            return
        with open(file_path, 'r') as f:
            data  = json.load(f)
            self.questions = data.get("questions", [])
            if not self.questions:
                print("No questions found in the file.")
            print(f"Loaded {len(self.questions)} questions.")


    # Select random questions
    def select_random_questions(self):
        self.selected_questions = random.sample(self.questions, min(self.num_questions, len(self.questions)))
        print(f"Selected {len(self.selected_questions)} random questions for the quiz.")


    # Ask a single question (multiple choice)
    def ask_question(self, question_dict):
        print(f"\n{question_dict['question']}")
        for idx, option in enumerate(question_dict["options"], start=1):
            print(f"{idx}. {option}")

        while True:
            try:
                answer = int(input("Your answer (1-4): ").strip()) - 1
                if 0 <= answer < len(question_dict["options"]):
                    break
                else:
                    print("Invalid choice. Enter a number between 1 and 4.")
            except ValueError:
                print("Invalid input. Enter a number between 1 and 4.")

        if answer == question_dict["correct"]:
            print(" Correct!")
            return 1
        else:
            correct_answer = question_dict["options"][question_dict["correct"]]
            print(f" Wrong! The correct answer is: {correct_answer}")
            return 0

    # Conduct the quiz
    def conduct_quiz(self):
        for q in self.selected_questions:
            self.score += self.ask_question(q)

    # Load previous high score
    def load_highscore(self):
        if Path(self.highscore_file).exists():
            with open(self.highscore_file, 'r') as f:
                try:
                    data = json.load(f)
                    self.highscore = data.get("highscore", 0)
                    print(f"Current high score: {self.highscore}")
                except json.JSONDecodeError:
                    self.highscore = 0
        else:
            print("No high score found. Starting fresh.")
            self.highscore = 0

    # Save high score if beaten
    def save_highscore(self):
        if self.score > self.highscore:
            print(f"Congratulations! New high score: {self.score}")
            with open(self.highscore_file, 'w') as f:
                json.dump({"highscore": self.score}, f)
        else:
            print(f"Your score: {self.score}. High score remains: {self.highscore}")

    # Show final results
    def show_results(self):
        print("\n=== Quiz Results ===")
        print(f"Your final score: {self.score}/{len(self.selected_questions)}")
        print(f"High score: {self.highscore}")


# Main function to run the quiz
def main():
    print("Welcome to the Quiz App!")
    while True:
        try:
            num = int(input("How many questions would you like to answer? (1-20): ").strip())
            if 1 <= num <= 20:
                break
            else:
                print("Enter a number between 1 and 20.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    quiz = Quiz(num_questions=num, highscore_file="highscores.json")
    quiz.load_questions("question.json")
    quiz.load_highscore()
    quiz.select_random_questions()
    quiz.conduct_quiz()
    quiz.show_results()
    quiz.save_highscore()


if __name__ == "__main__":
    main()