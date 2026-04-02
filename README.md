# Bowling Game

A simple Python implementation of a ten-pin bowling scoring engine.

## Project Files

- `bowling_game.py` — Core `BowlingGame` class that records rolls and calculates the final score.
- `example_usage.py` — Example scenarios demonstrating strikes, spares, gutter games, and regular frames.
- `test_bowling_game.py` — Unit tests for validating scoring rules and invalid input handling.

## Features

- Records individual rolls with `BowlingGame.roll(pins)`
- Computes the score for a full 10-frame game with `BowlingGame.score()`
- Supports:
  - strikes
  - spares
  - open frames
  - perfect games
- Validates roll input for integer values and proper pin range (0–10)

## Usage

Run the example script to see sample games and expected scoring behavior:

```bash
python example_usage.py
```

Or import and use the class directly:

```python
from bowling_game import BowlingGame

game = BowlingGame()
game.roll(10)  # strike
game.roll(3)
game.roll(6)
print(game.score())
```

## Testing

Run the unit tests with:

```bash
python -m unittest test_bowling_game.py
```

## Notes

- The implementation assumes standard ten-pin bowling rules.
- Only the `roll` method raises errors for invalid pin values;
  the `score` method assumes a complete game has been recorded.

## Example Scenarios Included

- Gutter game (all zeros)
- All ones game
- Single spare and strike cases
- Perfect game (12 consecutive strikes)
- Custom example game with mixed frames
