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
    """Calculate story difficulty from word length, unique letters, and blank density.

        Returns:
            str: "Hard" or "Standard".

        Primary author: David Adebamowo
        Technique claimed: Conditional expressions
        """
    total_words = max(len(self.raw_text.split()), 1)
    blank_density = len(self.prompts) / total_words
    
    total_length = 0
    total_unique_letters = 0
    for word in self.answer_key:
        cleaned = word.strip().lower()
        total_length += len(cleared)
        total_unique_letters += len(set(cleaned))
        
    avg_length = total_length/len(self.answer_key)
    avg_unique = total_unique_letters/ len(answer_key)
    difficulty_score = (avg_length * 0.5) + (avg_unique * 0.5) + (blank_density * 10)
        
    return "Hard" if difficulty_score >= 7.5 else "standard"

def __str__(self):
        """Return a formatted multi-line preview card for the story.

        Returns:
            str: Summary card with title, difficulty, blank count, and prompt types.

        Primary author: Jonah Martin
        Technique claimed: Magic methods other than __init__()
        """
        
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

        Primary author: Yasmin Kotb
        Technique claimed: Sequence unpacking
        """
        
    def check_word_variety(self, player_words):
        """Award +1 bonus point for each word not yet used in the game.

        Args:
            player_words (list[str]): Words submitted this turn.

        Returns:
            int: Number of brand-new words.

        Primary author: Yasmin Kotb
        Technique claimed: Set operations (union, intersection, difference, or symmetric difference) on sets or frozensets
        """
        
    def play_round(self, story):
        """Run one round where each player fills in the StoryTemplate.

        Args:
            story (StoryTemplate): The story object for this round.

        Returns:
            dict[str, int]: Points earned by each player this round.

        Primary author: Ethan Miller
        Technique claimed: Composition of two custom classes
        """
        
    def update_scores(self, round_scores):
        """Update cumulative totals, check high score, and print top 3.

        Args:
            round_scores (dict[str, int]): Points earned this round.

        Returns:
            list[tuple[str, int]]: Top three (player, score) pairs.

        Primary author: Quentin Ali
        Technique claimed: Use of a key function (which can be a lambda expression) with one of the following commands: list.sort(), sorted(), min(), or max()
        """
    def increase_round(self):
        """Increment the round counter and print remaining rounds.

        Returns:
            bool: True to keep playing, False when finished.

        Primary author: Jonah Martin
        Technique claimed: f-strings containing expressions
        """
    def reset_round(self):
        """Reset the round counter back to 1 at the end of a game.

        Primary author: Jonah Martin
        """
        
    def save_summary(self, filename="game_summary.txt"):
        """Save the final scores to a text file.

        Args:
            filename (str): Output file path.

        Primary author: Ethan Miller
        Technique claimed: with statements
        """  
        
    def run(self):
        """Run the full multi-round game loop."""
        
if __name__ == "__main__":
    raw_names = input("Enter player names separated by commas: ")
    names = [n.strip() for n in raw_names.split(",") if n.strip()] or ["Player 1"]
    game = MadLibsGame(player_names=names, max_rounds=2, story_file="stories.json")
    game.run()
    
        
    
        
