# 🎯 Number Guessing Game (Python)

A simple command-line number guessing game written in Python. The program randomly selects a number between 1 and 100, and the player attempts to guess it with feedback provided after each attempt.

---

## 📌 Features

* Generates a random number between **1 and 100**
* Accepts user input for guesses
* Provides hints:

  * "Too low"
  * "Too high"
* Handles invalid (non-numeric) input gracefully using exception handling
* Continues until the correct number is guessed

---

## 🧠 How It Works

1. The program uses Python's built-in `random` module to generate a secret number.
2. The user is prompted to guess the number.
3. After each guess:

   * If the guess is lower than the secret number → user is told it's too low
   * If higher → told it's too high
   * If correct → the game ends with a success message
4. If the user enters invalid input (like text), the program asks them to enter a valid number.

---

## ▶️ How to Run

1. Make sure you have Python installed (Python 3 recommended).

2. Save the script to a file, for example:

   ```
   guess_game.py
   ```

3. Run the script in your terminal or command prompt:

   ```
   python guess_game.py
   ```

---

## 💻 Code Overview

* `random.randint(1, 100)` → generates the secret number
* `while` loop → keeps the game running until the correct guess
* `try/except` → prevents crashes from invalid input

---
