class QuizGame:

    def __init__(self, file_name):
        self.file_name = file_name
        self.questions = []
        self.score = 0

    def load_questions(self):
        try:
            with open(self.file_name, "r") as file:
                for line in file:
                    if "|" in line:
                        q, a = line.strip().split("|")
                        self.questions.append((q.strip(), a.strip()))
        except FileNotFoundError:
            print("Questions file not found ")

    def ask_questions(self):
        for i, (question, answer) in enumerate(self.questions, start=1):
            user_answer = input(f"{i}. {question} ").strip().lower()
            
            if user_answer == answer.lower():
                print("Correct! ")
                self.score += 1
            else:
                print(f"Wrong  Correct answer: {answer}")

    def show_score(self):
        print("\nFinal Score:", self.score, "/", len(self.questions))

        if self.score == len(self.questions):
            print("Perfect score da ")
        elif self.score >= len(self.questions)//2:
            print("Super aa pannita ")
        else:
            print("Konjam practice panniko ")

    def start(self):
        print(" Welcome to Quiz Game \n")
        self.load_questions()
        self.ask_questions()
        self.show_score()


# Run the game
if __name__ == "__main__":
    game = QuizGame("questions.txt")
    game.start()