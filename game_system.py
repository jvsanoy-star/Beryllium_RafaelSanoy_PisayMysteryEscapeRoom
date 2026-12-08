from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault


cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]


def run_puzzle(puzzle):

    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    result = puzzle.check_answer(user_answer)

    if result:
        print("Correct answer!")
        print("Puzzle completed successfully!")

    else:
        print("Incorrect answer!")

        attempts = puzzle.get_attempts()
        remaining = 3 - attempts

        print("Incorrect attempts:", attempts)
        print("Remaining attempts:", remaining)

        if puzzle.is_locked_out():
            print("!!! SECURITY WARNING !!!")
            print("This puzzle has been permanently locked!")

    return result


def get_current_puzzle():

    for puzzle in escape_puzzles:

        if not puzzle.get_status():
            return puzzle

    return None


def view_progress():

    print("===== PUZZLE PROGRESS =====")

    found_unsolved = False
    index = 1

    for puzzle in escape_puzzles:

        if puzzle.get_status():
            status = "SOLVED"

        elif not found_unsolved:

            found_unsolved = True

            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"

        else:
            status = "LOCKED"

        print(f"{index}. {puzzle.puzzle_name} - {status}")
        index += 1


def view_attempts():

    print("===== INCORRECT ATTEMPTS =====")

    total_attempts = 0

    for puzzle in escape_puzzles:

        attempts = puzzle.get_attempts()

        print(f"{puzzle.puzzle_name}: {attempts}")

        total_attempts += attempts

    print("----------------------------")
    print("Total Incorrect Attempts:", total_attempts)


def solve_current_puzzle():

    current_puzzle = get_current_puzzle()

    if current_puzzle is None:

        print("====================================")
        print("        ESCAPE SUCCESSFUL!")
        print("  You have unlocked the laboratory!")
        print("====================================")

        return

    if current_puzzle.is_locked_out():

        print("!!! SECURITY WARNING !!!")
        print("This puzzle is permanently locked")
        print("You cannot proceed to the next puzzle")

        return

    result = run_puzzle(current_puzzle)

    if result:

        next_puzzle = get_current_puzzle()

        if next_puzzle is None:

            print("====================================")
            print("        ESCAPE SUCCESSFUL!")
            print("  You have unlocked the laboratory!")
            print("====================================")

        else:

            print("Puzzle completed!")
            print("The next puzzle is now available:", next_puzzle.puzzle_name)

    else:

        print("Return to the main menu to continue.")