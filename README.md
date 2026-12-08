# Pisay Mystery Escape Room
It is Friday afternoon at Philippine Science High School – Cordillera Administrative Region Campus. You and your partner are finishing a programming activity when the laboratory lights suddenly turn off. A mysterious message appears on the computer screen:

> "SYSTEM LOCKDOWN ACTIVATED! Solve the three challenges to unlock the laboratory!"

The laboratory door is locked, and the only way to escape is to solve three puzzles. Players must use their problem-solving and logical thinking skills to complete the challenges and unlock the laboratory exit.

This project is a Python-based escape room game consisting of three puzzles that players must complete in the correct order:

1. **Cipher Terminal** – Decode an encrypted message by identifying the correct answer.
2. **Logic Console** – Solve a mathematical puzzle to determine the original security code.
3. **Final Security Lock** – Combine clues gathered from the previous challenges to unlock the laboratory exit.

Each puzzle allows a maximum of **three incorrect attempts**. Once a player reaches the maximum number of incorrect attempts, the corresponding puzzle becomes permanently locked for the remainder of that game.

The program uses Python classes, object-oriented programming principles, and user input validation to create an interactive puzzle-solving experience.

***Do you have what it takes to escape?***

# How to Run the Program
1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Make sure Python 3 is installed on your computer.
4. Open the terminal in the project folder.
5. Run the following command:
6. python main.py
7. The main menu will appear.

# How to Play
Choose an option from the main menu:
1. View Puzzle Progress – Check the status of each puzzle.
2. Solve Current Puzzle – Attempt the next available puzzle.
3. View Incorrect Attempts – Check your incorrect attempts for each puzzle and the total.
4. Exit Game – Close the program.
Read each puzzle's instructions carefully and enter your answer when prompted. 
Remember that you only have three incorrect attempts for each puzzle, and you must solve them in order.

# Developers and Contributions
Developer A – Jeraiza Sanoy
Email: jvsanoy@carc.pshs.edu.ph
- Created the EscapePuzzle parent class in escape_puzzle.py.
- Developed the CipherPuzzle class in cipher_puzzle.py.
- Developed the LogicPuzzle class in logic_puzzle.py.
- Implemented the puzzle displays and answer-checking methods for the assigned puzzles.

Developer B – Zya Rafael
Email: zbrafael@carc.pshs.edu.ph
- Developed the CodeVault class in code_vault.py.
- Created the puzzle objects and puzzle list in game_system.py.
- Implemented the game functions for solving puzzles, viewing progress, and tracking incorrect attempts.
- Developed the main menu in main.py.

# Collaboration
- Both developers collaborated through GitHub by using separate branches, commits, pull requests, code reviews, and merging. 
- Both developers also worked together on testing and integrating the completed program.