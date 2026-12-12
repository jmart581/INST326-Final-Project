# Tantalum (TA) - Multiplayer Mad Libs Game

## 1. Project Overview
Tantalum is a multiplayer, text-based Mad Libs game developed in Python. Players compete by filling in missing words in prewritten stories using prompts such as nouns, verbs, and adjectives. The game allows multiple players to participate, tracks their scores across rounds, and displays the top three players after each round. Players work through different stories and use their creativity to complete each one. The goal is to create an interactive word game that combines creativity, word matching, and friendly competition.

## 2. Group Members
* David Adebamowo
* Quentin Ali
* Yasmin Kotb
* Jonah Martin
* Ethan Miller

## 3. Files and Their Purposes
* **`326Final/Final_326_Draft.py`**: The main script for the Mad Libs game containing the two classes (`StoryTemplate` and `MadLibsGame`), their methods, and the main game loop for running rounds and replaying.
* **`326Final/stories.json`**: A JSON file storing the saved program high score and the story templates used when running the game.
* **`326Final/final_tests.py`**: The unit tests used for testing story generation, difficulty calculations, JSON loading, answer matching, word variety bonuses, round progression, and summary output.
* **`326Final/game_summary.txt`**: A summary of the most recent completed game containing each player's final score (automatically created or overwritten when a game ends).
* **`README.md`**: Project documentation, run instructions, gameplay guide, annotated bibliography, and team attribution table.
* **`.gitignore`**: Tells Git to ignore local cache files such as `__pycache__/`.

## 4. How to Run the Program
The program requires **Python 3** and uses only the Python standard library (`json`, `unittest`). It does not take any command-line arguments; all player input is entered interactively after starting the script.

1. Open a terminal (e.g., Windows PowerShell).
2. Navigate to the `326Final` directory:
   ```powershell
   cd 326Final
   ```
3. Run the program:
   ```powershell
   python Final_326_Draft.py
   ```
4. *(Optional)* Run the unit tests:
   ```powershell
   python -m unittest final_tests.py -v
   ```

**Data File Format (`stories.json`):**  
Make sure `stories.json` is in the same directory as `Final_326_Draft.py`. It must be a JSON object with:
* `"high_score"` (`int`): Starting high score to beat.
* `"stories"` (`list` of objects): Each story must contain `"title"` (`str`), `"raw_text"` (`str` with `{}` blanks), `"prompts"` (`list[str]` matching the number of blanks), and `"answer_key"` (`list[str]` matching the number of blanks).

## 5. How to Play & Interpret the Output
1. Start the program using the instructions above.
2. Enter all player usernames on one line separated by commas (for example: `Ethan, Yasmin, Jonah`) and press Enter. Pressing Enter without typing defaults to `Player 1`.
3. At the start of each round, the game automatically loads the next story from `stories.json` and displays a preview card showing the title, difficulty (`Standard` or `Hard`, based on target-word length, unique letters, and blank density), number of blanks, and parts of speech needed.
4. Players take turns filling in each numbered blank based on the prompt provided. Empty entries are rejected and re-prompted.
5. Immediately after each player's turn, the game prints their completed story and score breakdown:
   * **Exact match (`+5 pts`):** Matches the target word in `answer_key` (case-insensitive).
   * **Stem match (`+3 pts`):** Shares the same root word after stripping common suffixes (`-ing`, `-ed`, `-es`, `-ly`, `-s`).
   * **Close spelling (`+2 pts`):** Within 2 character edits of the target word.
   * **Creative word (`+1 pt`):** Any other valid word.
   * **Originality bonus (`+1 pt` per word):** Earned for each word not yet used by any player during the current session.
6. After every player finishes the round, cumulative scores are updated, any new program high score is announced, and the **Top 3 Players** are displayed.
7. A full game lasts 3 rounds. At the end of the final round, the round counter resets to `1/3`, final scores are saved to `game_summary.txt`, and you can enter `y` to play another game or anything else to quit.

## 6. Annotated Bibliography
* **Word Blanks** ([Email to My Professor](https://www.wordblanks.com/mad-libs/humor/email-to-my-professor/), [A Doctor's Visit](https://www.wordblanks.com/mad-libs/health/a-doctors-visit/), [Self-Help Mad Libs](https://www.wordblanks.com/mad-libs/self-help/)): Used as inspiration for the three story templates in `stories.json`, adapted into 4-blank stories with custom prompts and target answer keys.

## 7. Attribution Table

