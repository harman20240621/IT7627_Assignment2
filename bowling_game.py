"""
Bowling Game Implementation
A module for calculating bowling game scores.
"""

class BowlingGame:
    """A simple ten-pin bowling game scoring engine."""

    def __init__(self):
        """Create a new game with no rolls recorded yet."""
        self.rolls: list[int] = []

    def roll(self, pins: int) -> None:
        """Record the number of pins knocked down in a single roll.

        Args:
            pins: Number of pins knocked down, between 0 and 10.

        Raises:
            TypeError: If pins is not an integer.
            ValueError: If pins is outside the range 0 to 10.
        """
        if not isinstance(pins, int):
            raise TypeError("pins must be an integer")
        if pins < 0 or pins > 10:
            raise ValueError("pins must be between 0 and 10")

        self.rolls.append(pins)

    def score(self) -> int:
        """Compute the total score for the current game."""
        score = 0
        frame_index = 0

        for frame in range(10):
            if self._is_strike(frame_index):
                score += 10 + self._strike_bonus(frame_index)
                frame_index += 1
            elif self._is_spare(frame_index):
                score += 10 + self._spare_bonus(frame_index)
                frame_index += 2
            else:
                score += self.rolls[frame_index] + self.rolls[frame_index + 1]
                frame_index += 2

        return score

    def _is_strike(self, frame_index: int) -> bool:
        return frame_index < len(self.rolls) and self.rolls[frame_index] == 10

    def _is_spare(self, frame_index: int) -> bool:
        return (
            frame_index + 1 < len(self.rolls)
            and self.rolls[frame_index] + self.rolls[frame_index + 1] == 10
        )

    def _strike_bonus(self, frame_index: int) -> int:
        return self.rolls[frame_index + 1] + self.rolls[frame_index + 2]

    def _spare_bonus(self, frame_index: int) -> int:
        return self.rolls[frame_index + 2]


if __name__ == "__main__":
    try:
        from example_usage import main as example_main
        example_main()
    except ImportError:
        print("This file defines BowlingGame. Run example_usage.py to execute sample games.")
