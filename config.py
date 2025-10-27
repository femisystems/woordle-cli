from dataclasses import dataclass, field, replace
from typing import List
import argparse
from __init__ import __version__, __app_name__
from typing import Optional

class Colors:
    # Text colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    GREY = '\033[90m'

    # Bright colors
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'

    # Background colors
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'

     # Styles
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'


@dataclass
class Messages:
    prompts: dict = field(default_factory=lambda: {
        'input_player_name': 'Enter your name: ',
        'input_guess_prompt': 'Please enter your 5-letter guess: ',
        'ask_restart_message': 'Would you like to play again? (y/n): '
    })
    game_flow: dict = field(default_factory=lambda: {
        'invalid_input_message': '❌ Invalid input! Make sure your guess is a 5-letter word with alphabets only. ❌',
        'welcome_message': '🎉 Welcome to Woordle! Can you guess the 5-letter word in 6 tries? 🎉\n Goodluck, player!\n',
        'victory_message': '🎉 Congratulations! You guessed the word correctly!✅✅ 🎉',
        'incorrect_guess_message': '❌ Incorrect guess. Try again! ❌',
        'attempt_message': 'Attempt {attempt_number}: ',
        'result_header': 'Here are your results so far:',
        'out_of_attempts_message': '😞 Out of attempts! The correct word was: {word} 😞. Better luck next time!',
        'final_stats_message': '🏆 Here are your final stats: 🏆',
        'config_error_message': '⚠️ Error loading game configuration: {error} ⚠️'
    })

_messages: Optional[Messages] = None

def get_messages() -> Messages:
    global _messages
    if _messages is not None:
        return _messages
    _messages = Messages()
    return _messages

@dataclass
class Player:
    name: str

@dataclass
class GameConfig:
    word_length: int = 5
    max_attempts: int = 6
    allowed_characters: str = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    words_file_path: str = 'words.txt'
    match_score: float = 1.0
    partial_match_score: float = 0.5
    no_match_score: float = 0.0
    enable_colored_output: bool = True
    grid_row: List[str] = field(default_factory=lambda: [''] * 5)
    grid_template: List[List[str]] = field(default_factory=lambda: [
        [''] * 5 for _ in range(6)
    ])
    validation_bounds: dict = field(default_factory=lambda: {
        'upper_case': (65, 90),
        'lower_case': (97, 122)
    })
    validation_rules: dict = field(default_factory=lambda: {
        'non_empty': True,
        'length': 5,
        'alphabets_only': True
    })
    player: Player = field(default_factory=lambda: Player(name='Guest'))
    messages: Messages = field(default_factory=lambda: get_messages())

    ### Special configs ###
    debug_mode: bool = False
    hint_enabled: bool = False
    cheat_mode: bool = False

_game_config: Optional[GameConfig] = None

def get_config():
    global _game_config
    if _game_config is not None:
        return _game_config

    cfg = GameConfig()
    parser = argparse.ArgumentParser(
        prog=__app_name__,
        description="Get 6 chances to guess a 5-letter word.",
        usage='%(prog)s [options]'
    )
    parser.add_argument('-c', '--cheat-mode', action='store_true')
    parser.add_argument('-i', '--hint-enabled', action='store_true')
    parser.add_argument('-v', '--version', action='version', version=f'Woordle {__version__}')
    parser.add_argument('-d', '--debug', action='store_true', default=False)

    game_options = parser.parse_args()
    _game_config = replace(
        cfg,
        cheat_mode=game_options.cheat_mode,
        hint_enabled=game_options.hint_enabled,
        debug_mode=game_options.debug
    )
    return _game_config
