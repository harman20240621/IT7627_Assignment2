import unittest

from bowling_game import BowlingGame


class BowlingGameTest(unittest.TestCase):
    def setUp(self):
        self.game = BowlingGame()

    def roll_many(self, rolls):
        for pins in rolls:
            self.game.roll(pins)

    def test_gutter_game(self):
        self.roll_many([0] * 20)
        self.assertEqual(self.game.score(), 0)

    def test_all_ones(self):
        self.roll_many([1] * 20)
        self.assertEqual(self.game.score(), 20)

    def test_one_spare(self):
        self.roll_many([5, 5, 3] + [0] * 17)
        self.assertEqual(self.game.score(), 16)

    def test_one_strike(self):
        self.roll_many([10, 3, 4] + [0] * 16)
        self.assertEqual(self.game.score(), 24)

    def test_perfect_game(self):
        self.roll_many([10] * 12)
        self.assertEqual(self.game.score(), 300)

    def test_example_game(self):
        self.roll_many([10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8])
        self.assertEqual(self.game.score(), 190)

    def test_invalid_pins_negative(self):
        with self.assertRaises(ValueError):
            self.game.roll(-1)

    def test_invalid_pins_too_many(self):
        with self.assertRaises(ValueError):
            self.game.roll(11)


if __name__ == "__main__":
    unittest.main()
