from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)
        self.puzzle_name = "Logic Console"
        self.__answer = 15

    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print("A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print("What is the original security code?")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        user_answer = user_answer.strip()
        try:
            user_answer = int(user_answer)
        except ValueError:
            self.record_attempt()
            return False

        if user_answer == self.__answer:
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False
