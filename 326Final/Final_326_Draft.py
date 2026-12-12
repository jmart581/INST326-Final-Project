import json

class StoryTemplate:

    def __init__(self, title, raw_text, prompts, answer_key):
            """Initialize a StoryTemplate.

        Args:
            title (str): Title of the story.
            raw_text (str): Story text with {} blanks.
            prompts (list[str]): Part-of-speech hints for each blank.
            answer_key (list[str]): Target words for scoring.
        """
            self.title = title
            self.raw_text = raw_text
            self.prompts = prompts
            self.answer_key = answer_key
            
    def generate_story(self, player_words):
        """Fill all {} blanks in the story with the player's words.

        Args:
            player_words (list[str]): Words entered by the player.

        Returns:
            str: The completed story.

        Raises:
            ValueError: If word count mismatches blanks or a word is empty.

        Primary author: David Adebamowo
        Technique claimed: Comprehensions or generator expressions
        """
        if self.raw_text.count("{}") != len(player_words):
            raise ValueError("The number of words must match the number of blanks.")

        cleaned = [word.strip() for word in player_words]

        if any(not word for word in cleaned):
            raise ValueError("Player words cannot be empty.")

        completed = self.raw_text

        for word in cleaned:
            completed = completed.replace("{}", word, 1)

        return completed
      
    def get_difficulty(self):
        """Calculate story difficulty from word length, unique letters,
        and blank density.

        Returns:
            str: "Hard" or "Standard".

        Primary author: David Adebamowo
        Technique claimed: Conditional expressions
        """
        if not self.answer_key:
            return "Standard"

        total_words = max(len(self.raw_text.split()), 1)
        blank_density = len(self.prompts) / total_words

        total_length = 0
        total_unique_letters = 0

        for word in self.answer_key:
            cleaned = word.strip().lower()
            total_length += len(cleaned)
            total_unique_letters += len(set(cleaned))

        avg_length = total_length / len(self.answer_key)
        avg_unique = total_unique_letters / len(self.answer_key)

        difficulty_score = (
            (avg_length * 0.5)
            + (avg_unique * 0.5)
            + (blank_density * 10)
        )

        return "Hard" if difficulty_score >= 7.5 else "Standard"
    
    def __str__(self):
        """Return a formatted multi-line preview card for the story.

        Returns:
            String with summary card with title, difficulty, blank count, and prompt types.

        Primary author: Jonah Martin
        Technique claimed: Magic methods other than __init__()
        """
        prompt_counts = {}
        for prompt in self.prompts:
            prompt_counts[prompt] = prompt_counts.get(prompt, 0) + 1

        breakdown = ", ".join(
            f"{count} {label}" for label, count in prompt_counts.items()
        )
        lines = [
            f"Title: {self.title}",
            f"Difficulty: {self.get_difficulty()} ({len(self.prompts)} blanks)",
            f"Needed: {breakdown}",
        ]
        return "\n".join(lines)
        
class MadLibsGame:
    """Manages players, rounds, stories, word originality, and scores."""

    def __init__(self, player_names, max_rounds, story_file):
        """Initialize game state.

        Args:
            player_names (list[str]): Participating player usernames.
            max_rounds (int): Number of rounds to play.
            story_file (str): Path to the JSON story file.
        """
        self.players = {name: 0 for name in player_names}
        self.max_rounds = max_rounds
        self.current_round = 1
        self.high_score = 0
        self.used_words = set()
        self.stories = self.load_stories(story_file)
    
    def load_stories(self, filepath):
        """Load stories and saved high score from a JSON file.

        Args:
            filepath (str): Path to the JSON file.

        Returns:
            list[StoryTemplate]: Loaded StoryTemplate objects.

        Primary author: Quentin Ali
        Technique claimed: Use of json.dumps(), json.loads(), json.dump(), or json.load()
        """
        
        with open (filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
            
        self.high_score = data.get("high_score", 0)
        return [
            StoryTemplate(s["title"], s["raw_text"], s["prompts"], s["answer_key"])
            for s in data["stories"]

        ]
        
    def answer_matching(self, guesses, answer_key):
        """Score guesses using a stemmed and Levenshtein edit-distance algorithm.

        Exact matches earn 5 points. Stemmed matches (after stripping common
        English suffixes) earn 3 points. Near-misses within a Levenshtein edit
        distance of 2 earn 2 points. All other valid words earn 1 point.

        Args:
            guesses (list[str]): Words entered by the player.
            answer_key (list[str]): Target words for the story.

        Returns:
            tuple[int, list[str]]: Total points and feedback messages.

        Raises:
            ValueError: If guesses and answer_key have different lengths.

        Primary author: Ethan Miller
        Technique claimed: Sequence unpacking
        """
        if len(guesses) != len(answer_key):
            raise ValueError("The numner of guesses must match the number of answers. ")
        
        suffixes = ("ing", "ed", "es", "ly", "s")
        points = 0
        notes = []
        
        def get_stem(word):
            for suffix in suffixes:
                if word.endswith(suffix) and len(word) > len(suffix) + 2:
                    return word[: -len(suffix)]
            return word
        for guess, target in zip(guesses, answer_key):
            clean_guess, clean_target = guess.strip().lower(), target.strip().lower()
            
            if clean_guess == clean_target:
             points += 5
             notes.append(f"'{guess}': Exact match (+5)")
             continue
            
            if get_stem(clean_guess) == get_stem(clean_target):
                points += 3
                notes.append(f"'{guess}': Stem match with '{target}' (+3)")
                continue
            
            #counts the spelling difference from left to right
            edits = 0
            guess_pos = 0
            target_pos = 0
            while guess_pos < len(clean_guess) and target_pos < len(clean_target):
                if clean_guess[guess_pos] == clean_target[target_pos]:
                    guess_pos += 1
                    target_pos += 1
                else:
                    edits += 1
                    if len(clean_guess) > len(clean_target):
                        guess_pos += 1
                    elif len(clean_target) > len(clean_guess):
                        target_pos += 1
                    else:
                        guess_pos += 1
                        target_pos += 1
            edits += (len(clean_guess) - guess_pos) + (len(clean_target) - target_pos)

            if edits <= 2:
                points += 2
                notes.append(f"'{guess}': Close spelling to '{target}' (+2)")
            else:
                points += 1
                notes.append(f"'{guess}': Creative word (+1)")

        return points, notes

    def check_word_variety(self, player_words):
        """Award +1 bonus point for each word not yet used in the game.

        Args:
            player_words (list[str]): Words submitted this turn.

        Returns:
            int: Number of brand-new words.

        Primary author: Yasmin Kotb
        Technique claimed: Set operations (union, intersection, difference, or symmetric difference) on sets or frozensets
        """

        new_words = {
            word.strip().lower() for word in player_words
        } - self.used_words

        self.used_words = self.used_words.union(new_words)

        return len(new_words)
   
    def play_round(self, story):
        """Run one round where each player fills in the StoryTemplate.

        Args:
            story (StoryTemplate): The story object for this round.

        Returns:
            dict[str, int]: Points earned by each player this round.

        Primary author: Ethan Miller
        Technique claimed: Composition of two custom classes
        """
        print(f"\n=== Story ===\n{story}")
        round_scores = {}
        
        for player in self.players:
            print(f"\n{player}, it is your turn")
            words = []
            
            for i, hint in enumerate(story.prompts, start=1):
                word = input(f"Word {i}/{len(story.prompts)} ({hint}): ").strip()
                while not word:
                    word = input("Cannot be empty, try again: ").strip()
                words.append(word)

            base_pts, notes = self.answer_matching(words, story.answer_key)
            bonus = self.check_word_variety(words)
            round_scores[player] = base_pts + bonus

            print("\n" + story.generate_story(words))
            for note in notes:
                print(f"  - {note}")
            print(f"{player} earned {base_pts} + {bonus} originality bonus = {base_pts + bonus} pts.")

        return round_scores
                
    def update_scores(self, round_scores):
        """Update cumulative totals, check high score.

        Args:
            round_scores (dict[str, int]): Points earned this round.

        Returns:
            list[tuple[str, int]]: Top three (player, score) pairs.

        Primary author: Quentin Ali
        """
        #update cumulative scores
        for player, score in round_scores.items():
            self.players[player] += score
            
        #check for new highscore
        current_high = max(self.players.values())
        
        if current_high > self.high_score:
            self.high_score = current_high
            print(f"New Program high score:{self.high_score}")

        return self.get_top_three()
        
    def get_top_three(self)
        """Detemine and displaythe top three players
        
        Args: N/A
        
        Returns: list[tuple[str, int]]: Top three (player, score) pairs
        
        Primary author; Quentin Ali
        
        Technique claimed: Use of a key function 
            (which can be a lambda expression) with one of the following commands: 
            list.sort(), sorted(), min(), or max()
        """
        #determine top three players
        top_three = sorted(
            self.players.items(),
            key=lambda item: item[1],
            reverse=True
            )[:3]
        
        print("\n--- TOP 3 PLAYERS ---")
        for player, score in top_three:
            print(f"{player}: {score}")
            
        return top_three
        
    def increase_round(self):
        """Increment the round counter and print remaining rounds.

        Returns:
            bool: True to keep playing, False when finished.

        Primary author: Jonah Martin
        Technique claimed: f-strings containing expressions
        """
        if self.current_round >= self.max_rounds:
            print(f"\nGame over after {self.max_rounds} rounds!")
            self.reset_round()
            return False
        
        self.current_round += 1
        if self.current_round == self.max_rounds:
            print(f"\nFinal Round!! (Round {self.current_round}/{self.max_rounds})")
        else:
            print(
                f"\nStarting Round: {self.current_round}/{self.max_rounds} "
                f"({self.max_rounds - self.current_round} left after this)."     
            )
        return True
    
    def reset_round(self):
        """Reset the round counter back to 1 at the end of a game.

        Primary author: Ethan Miller
        """
        self.current_round = 1
        print(f"Round counter reset to {self.current_round}/{self.max_rounds}.")
        
    def save_summary(self, filename="game_summary.txt"):
        """Save the final scores to a text file.
    
        Args:
            filename (str): Output file path.
    
        Side Effects:
            Creates a text file containing each player's final score.
    
        Primary author: Yasmin Kotb
        Technique claimed: with statements
        """
        with open(filename, "w", encoding="utf-8") as file:
            file.write("Game Summary\n")
            file.write("============\n")
    
            for player, score in self.players.items():
                file.write(f"{player}: {score} points\n")
    
        print(f"Game summary saved to {filename}")
        
    def run(self):
        """Run the full multi-round game loop."""
        while True:
            story = self.stories[(self.current_round -1) % len(self.stories)]
            round_scores = self.play_round(story)
            self.update_scores(round_scores)
            if not self.increase_round():
                break
        self.save_summary()
            
if __name__ == "__main__":
    raw_names = input("Enter player names separated by commas: ")
    names = [n.strip() for n in raw_names.split(",") if n.strip()] or ["Player 1"]
    game = MadLibsGame(player_names=names, max_rounds=3, story_file="stories.json")

    while True:
        game.run()
        again = input("\nPlay another game? (y/n): ").strip().lower()
        if again != "y":
            break
        
    
        
