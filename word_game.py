"""Compute a team's score for a (fictitious) word game.

In this game, two players independently find words in a matrix of letters.
Each player's words are added to a text file with one word per line. Duplicates
are removed from each player's list. For each word that appears on both players'
lists, the team's score increases by the number of letters in the word minus 2
(words less than three characters long are not worth any points).
"""


from argparse import ArgumentParser
import sys


class PlayerWords():
    """A wrapper around the words found by one player.
    
    Attributes: 
    words (set of str): the set of words found by the player
    """
    
    def __init__(self, filepath):
        """Initialize a PlayerWords object: read words from a file and set them
        in the 'words' attribute.
        
        Args:
            filepath(str): a path to a text file with one word per line
            
        Side effects:
            vcreates and populates the attribute 'words'.
        """
        with open(filepath, 'r', encoding="utf-8") as f:
            for line in f:
                self.words.add(line.strip().lower)

    def score(self, partner):
        """Compute a score for the game.
        
        Args:
            partner(PlayerWords): `self`'s partner. 
            
        Returns:
            int: the team's score.
        """
        score = 0
        for word in self.words & partner.words:
            if len(word) > 2:
                score += len(word) - 2
            return score
        
    
    def main(player1path, player2path):
        """Read two player's words and compute their score.
        
        Args:
            player1path(str): The file containing player 1's word
            player2path(str): The file containing player 2's word
            
        Side effects:
            writes the score to stdout.    
         """
        player1 = PlayerWords(player1path)
        player2 = PlayerWords(player2path)
        print(f"YOur team score {player1.score(player2path)} points.")

def parse_args(arglist):
    """Parse command line arguments.
    
    Expect two mandatory arguments:
        - str: path to a text file containing words found by player 1.
        - str: path to a text file containing words found by player 2.
    
    Args:
        arglist (list of str): arguments from the command line.
    
    Returns:
        namespace: the parsed arguments, as a namespace.

    """
    parser = ArgumentParser()
    parser.add_argument("wordfile1", help="file containing player 1's words")
    parser.add_argument("wordfile2", help="file containing player 2's words")
    return parser.parse_args(arglist)


if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    main(args.wordfile1, args.wordfile2)
