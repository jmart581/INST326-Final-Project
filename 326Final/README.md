Tantalum (TA) - Multiplayer Mad Libs Game
1. Project Overview
      Tantalum is a multiplayer, text based Mad Libs game developed in Python. Players complete by        filling in missing words in prewritten stories using prompts such as nouns, verbs, and              adjectives. The game allows multiple players to participate, tracks their scores across             rounds, and displayed the top three players at the end. Players can choose from different           stories and use their creativity to complete each one.The goal is to create an interactive          word game that combines creativity, word matching, and friendly competition.

2. Group Members
   David Adebamowo
   Quentin Ali
   Yasmin Kotb
   Jonah Martin
   Ethan Miller

3. Files and Their Purposes
   '326Final/Final_326_Draft.py' The main script for the Madlibs game containing 2 classes that being 'StoryTemplate' and 'MadLibsGame' along with functions and the final loop at the end for round adjustment
    '326Final/stories.json' A JSON file storing the saved program scores and the templates for the stories used when running
    '326Final/final_tests.py' The unit tests for used for testing the story generation, difficulty calculations, answer matching and word variety bonuses
    '326Final/game_summary.txt' summary of the most recent game containing the players ranked lowest to highest based off their scores





5. How to Run the Program
   The program requires Python 3.
     1. Open a terminal.
     2. Navigate to the 326Final directory:
           cd 326Final Run the program: python Final_326_Draft.py
   Make sure stories.json is in the same directory as the main Python program.



6. How to Play
      1. How to Play Start the program using the instructions above.
      2. Enter the number of players.
      3. Each player enters their username.
      4. Select one of the available stories.
      5. Players take turns filling in the missing words based on the prompts provided.
      6. Once everyone has entered their words, the game generates the completed stories.
      7. Players receive points based on how well their answers match the target words.
      8. Scores are tracked across rounds.
      9. At the end of the game, the top three players are displayed.
   The game also provides a summary of the final scores.

7. Attribution Table

         Method/Function      Primary Author            Techniques Demonstrated
         generate_story()          David Adebamowo          Comprehensions or generator
                                                               expressions
         get_difficulty()          David Adebamowo          Conditional expressions

         __str__()                 Jonah Martin              Magic methods other than
                                                               __init__()
         load_stories()            Quentin Ali               JSON processiong(json.load)

         answer_matching()         Ethan Miller               Sequence unpacking

         check_word_variety()      Yasmin Kotb                Set operations

         play_round()              Ethan Miller               Sequence unpacking

         update_scores()           Quentin Ali                n/a

         get_top_three()           Quentin Ali                Key function(sorted...,
                                                                key=lambda ...))
         increase_round()          Jopnah Martin              f-strings containing expressions

         reset_round               Ethan Miller               N/A

         save_summary              Yasmin Kotb                with statements

         run()                     Ethan Miller               N/A

   











