import unittest
from utils import is_guess_valid

class TestUtils(unittest.TestCase):
    def test_valid_guess(self):
        self.assertTrue(is_guess_valid('APPLE'))
        self.assertTrue(is_guess_valid('STINT'))

    def test_invalid_length(self):
        self.assertFalse(is_guess_valid('APP'))
        self.assertFalse(is_guess_valid('APPLES'))

    def test_non_alpha(self):
        self.assertFalse(is_guess_valid('APPL3'))
        self.assertFalse(is_guess_valid('12345'))
        self.assertFalse(is_guess_valid('A PLE'))

if __name__ == '__main__':
    unittest.main()
