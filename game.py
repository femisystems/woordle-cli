from typing import List
from renderer import Renderer
from score_engine import ScoreEngine
from config import GameConfig
import utils
import random

class Game:
    words = utils.get_words()

    def __init__(self, game_config: GameConfig) -> None:
        self.game_config = game_config

    def _prepare_game(self):
        self.score = 0
        self.target_word = random.choice(self.words).upper()
        self.attempts: List[List[str]] = []
        self.attempt_stats: List[List[str]] = []
        self.game_ended = False

        """Initialize score engine and renderer"""
        self.score_engine = ScoreEngine(self.game_config, self.target_word)
        self.renderer = Renderer(self.game_config)

    def start(self) -> None:
        self._prepare_game()
        if self.game_config.debug_mode:
            self.run_debug()
        else:
            self._run()

    def run_debug(self) -> None:
        self._prepare_game()
        print(f'[DEBUG] Target word is: {self.target_word}')

        """Simulate guesses"""
        guess = input(self.game_config.messages.game_flow['attempt_message'].format(attempt_number= 1)).strip().upper()
        print(f'{self.target_word}: {[1.0, 1.0, 1.0, 1.0, 1.0]}')
        print(f'{guess}: {self.score_engine.score(guess)[0]}')

    def show_result(self, message: str) -> None:
        print(message)
        self.renderer.show_result(self.attempts)

        if self.game_ended:
            print(self.game_config.messages.game_flow['final_stats_message'])
            self.renderer.show_result(self.attempt_stats)

    def show_stats(self, message: str) -> None:
        print(message)
        self.renderer.show_stats(self.attempt_stats)

    def _run(self) -> None:
        self.renderer.render_grid_template()
        for a in range(0, self.game_config.max_attempts):
            """
                For each attempt:
                - collect guess
                - validate that word meets basic criteria
                - Compute word score
                - Add score to attempts
            """
            guess = ''
            valid_guess = False

            """validate guess"""
            while not valid_guess:
                guess = input(self.game_config.messages.game_flow['attempt_message'].format(attempt_number=a + 1)).strip().upper()
                valid_guess = utils.is_guess_valid(guess)

                if not valid_guess:
                    print(self.game_config.messages.game_flow['invalid_input_message'])
                    continue

            """
            Compute score for the current guess and log the attempt result
            """
            (weight, score) = self.score_engine.score(guess)
            (attempt, attempt_stats) = utils.gen_result_row(guess, weight)

            self.attempts.append(attempt)
            self.attempt_stats.append(attempt_stats)
            self.score = score

            """Render results so far"""
            if score == 5:
                self.game_ended = True
                self.show_result(self.game_config.messages.game_flow['victory_message'])
                break
            else:
                self.show_result(self.game_config.messages.game_flow['incorrect_guess_message'])

        self.game_ended = True
        if self.score != 5:
            self.show_result(self.game_config.messages.game_flow['out_of_attempts_message'].format(word=self.target_word))

        self._restart()

    def _restart(self):
        answer = input('Thank you for playing! Would you like to play again? [y/n]').lower()
        if answer in ['y', 'yes']:
            self.start()
        else:
            raise SystemExit()