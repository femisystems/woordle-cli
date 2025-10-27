from typing import List, Tuple
from config import GameConfig

class ScoreEngine:
    """"
    The ScoreSystem class is responsible of
    handling the score calcuation for each attempt
    """

    def __init__(self, game_config: GameConfig, target_word: str):
        self.game_config = game_config
        self._target_word = target_word
        self._weights: List[float] = []
        self._matches: List[int] = []
        self._reset()

    def _reset(self):
        self._weights = []
        self._matches = []

    def score(self, guess: str) -> Tuple[List[float], float]:
        weight = self.calc_weight(guess)
        return (weight, sum(weight))

    def calc_weight(self, guess: str) -> List[float]:
        self._reset()
        target = list(self._target_word)
        guess = list(guess)
        weights = [0.0] * len(guess)
        used = [False] * len(target)

        # First pass: check for exact matches
        for i, char in enumerate(guess):
            if char == target[i]:
                weights[i] = self.game_config.match_score
                used[i] = True

        # Second pass: check for partial matches
        for i, char in enumerate(guess):
            if weights[i] == self.game_config.match_score:
                continue
            for j, t_char in enumerate(target):
                if not used[j] and char == t_char:
                    weights[i] = self.game_config.partial_match_score
                    used[j] = True
                    break
                else:
                    weights[i] = self.game_config.no_match_score

        self._weights = weights
        return self._weights

    def calc_weight_old(self, guess: str) -> List[float]:
        self._reset()
        for i in range(0, len(guess)):
            char = guess[i]
            char_in_target = self._target_word[i]

            pos = self._target_word.find(char)
            char_exists_at_pos = char == char_in_target
            weight = 0.0

            print(f'Calculating weight for char: {char} at pos {i} | target char: {char_in_target} | pos in target: {pos}')

            if pos < 0 or char in self._matches and not char_exists_at_pos:
                """
                Char does not exist in target
                or it's been previously matched at the same index
                """
                weight = self.game_config.no_match_score
            elif pos > -1 and not char_exists_at_pos:
                print(f'Partial match for char: {char} at pos {i}')
                weight = self.game_config.partial_match_score
            else:
                weight = self.game_config.match_score

            self._weights.append(weight)
            self._matches.append(char_in_target)
        return self._weights

