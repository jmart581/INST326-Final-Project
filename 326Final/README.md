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

## 5. How to Play 
To Run the program you can open either your Terminal on Mac or Windows Powershell. Follwing this navigate to the 326Final folder and if you are on mac tpye python3 Final_326_Draft.py and on Windows enter pyhton  Final_326_Draft.py. Following this players will be prompted to enter tyhe player names seperated by commas. The players will be shwon the story title, how many words,  the difficulty and the types of words. Then the player will be asked to enter the word based off the type of word it is. Right after each player finishes their turn, the game prints their completed story along with a score breakdown. Players earn +5 points for an exact match to the target word in the answer key, +3 points for a stem match (sharing the same root after stripping common endings like -ing, -ed, -es, -ly, or -s), +2 points for close spelling (within 2 character edits of the target word), and +1 point for any other creative word. Players also earn an originality bonus of +1 point per word for each word that has not been used yet by any player in the current game. Scores are tracked across 3 rounds, with the top three players displayed and any new program high score announced after each round. Once the final round finishes, the round counter resets, final scores are saved to game_summary.txt, and players are asked whether they would like to play another game (y/n).

## 6. Annotated Bibliography
* **Word Blanks** ([Email to My Professor](https://www.wordblanks.com/mad-libs/humor/email-to-my-professor/), [A Doctor's Visit](https://www.wordblanks.com/mad-libs/health/a-doctors-visit/), [Self-Help Mad Libs](https://www.wordblanks.com/mad-libs/self-help/)): Used as inspiration for the three story templates in `stories.json`, adapted into 4-blank stories with custom prompts and target answer keys.

## 7. Attribution Table
   |Method/Function | Primary Author | Techniques Demonstrated|
   |:---------------|:---------------|:-----------------------|
   generate_story() | David Adebamowo | Comprehensions or generator expressions
   get_difficulty() | David Adebamowo | Conditional expressions
   __str__() | Jonah Martin | Magic methods other than __init__()
   load_stories() | Quentin Ali | JSON processiong(json.load)
   answer_matching() | Ethan Miller | Sequence unpacking
   check_word_variety() | Yasmin Kotb | Set operations
   play_round() | Ethan Miller | Sequence unpacking
   update_scores() | Quentin Ali | N/A
   get_top_three() | Quentin Ali | Key function(sorted..., key=lambda ...))
   increase_round() | Jopnah Martin | f-strings containing expressions
   reset_round | Ethan Miller | N/A
   save_summary | Yasmin Kotb | with statements
   run() | Ethan Miller | N/A
