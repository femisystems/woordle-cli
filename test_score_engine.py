import unittest
from score_engine import ScoreEngine
from config import GameConfig

class TestScoreEngine(unittest.TestCase):
    def setUp(self):
        self.config = GameConfig()

    def test_exact_match(self):
        engine = ScoreEngine(self.config, 'APPLE')
        weights = engine.calc_weight('APPLE')
        self.assertEqual(weights, [1.0, 1.0, 1.0, 1.0, 1.0])

    def test_partial_match(self):
        engine = ScoreEngine(self.config, 'APPLE')
        weights = engine.calc_weight('PLEAP')
        self.assertEqual(weights, [0.5, 0.5, 0.5, 0.5, 0.5])

    def test_no_match(self):
        engine = ScoreEngine(self.config, 'APPLE')
        weights = engine.calc_weight('XXXXX')
        self.assertEqual(weights, [0.0, 0.0, 0.0, 0.0, 0.0])

    def test_mixed_match(self):
        engine = ScoreEngine(self.config, 'APPLE')
        weights = engine.calc_weight('APPLY')
        self.assertEqual(weights, [1.0, 1.0, 1.0, 1.0, 0.0])

if __name__ == '__main__':
    unittest.main()
