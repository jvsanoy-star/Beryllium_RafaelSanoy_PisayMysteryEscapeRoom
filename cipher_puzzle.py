from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("Decode the encrypted message:")
        print("QJTBZ")
        print("Hint: Move each letter one position backwards in the alphabet.")

    def is_correct(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        user_answer = user_answer.strip().upper()
        if user_answer == self.__answer:
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False
