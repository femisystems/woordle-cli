import unittest
from config import GameConfig, Messages, Colors

class TestConfig(unittest.TestCase):
    def test_game_config_defaults(self):
        config = GameConfig()
        self.assertEqual(config.max_attempts, 6)
        self.assertEqual(config.word_length, 5)
        self.assertTrue(hasattr(config, 'debug_mode'))

    def test_messages(self):
        messages = Messages()
        self.assertIn('welcome_message', messages.game_flow)
        self.assertIn('input_player_name', messages.prompts)

    def test_colors(self):
        self.assertTrue(hasattr(Colors, 'GREEN'))
        self.assertTrue(hasattr(Colors, 'RESET'))

if __name__ == '__main__':
    unittest.main()
