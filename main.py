#!/usr/bin/env python3
from dataclasses import dataclass
from game import Game
from config import Player, Colors, get_config, get_messages

messages = get_messages()

def main():
    """
    This is the entry point into the game

    The main function introduces the game, collects the user specified
    options and starts a new game session
    """
    try:
        game_config = get_config()
    except Exception as e:
        print(Colors.RED + messages.game_flow['config_error_message'].format(error=str(e)) + Colors.RESET)
        raise SystemExit()

    try:
        print(Colors.YELLOW + messages.game_flow['welcome_message'] + Colors.RESET)
        player_name = input(messages.prompts['input_player_name'])

        if player_name.strip() == '':
            print(Colors.RED + 'You will now play as a Guest' + Colors.RESET)
        else:
            player = Player(name=player_name)
            game_config.player = player

        """Start a new game session"""
        game = Game(game_config)
        game.start()
    except KeyboardInterrupt:
        print("Game interrupted!")
        raise SystemExit()

if __name__ == "__main__":
    main()