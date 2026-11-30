# threedot

A Pygame implementation and A\* solver for the **Three Dot** puzzle, where all three colored dots (red, green, yellow) move together on each step until they reach their matching targets.

## Running

```bash
python driver.py
```

## Modes & Controls

At startup, choose a mode by clicking a button or pressing a key:

- **You Play** (`1` or `P`): Move the dots with the arrow keys (`↑`, `↓`, `←`, `→`). Press `A` at any time to auto-solve from the current board state.
- **Auto Solve** (`2` or `A`): Computes a solution using A\* search (`Board.find_path`) and animates each move with a 400 ms delay.
- **General**: Press `R` to reset to the mode menu, or `ESC` to quit.

A Pygame implementation and A\* solver for the **Three Dot** puzzle, where all three colored dots (red, green, yellow) move together on each step until they reach their matching targets.

## Running

```bash
python driver.py
```

## Modes & Controls

At startup, choose a mode by clicking a button or pressing a key:

- **You Play** (`1` or `P`): Move the dots with the arrow keys (`↑`, `↓`, `←`, `→`). Press `A` at any time to auto-solve from the current board state.
- **Auto Solve** (`2` or `A`): Computes a solution using A\* search (`Board.find_path`) and animates each move with a 400 ms delay.
- **General**: Press `R` to reset to the mode menu, or `ESC` to quit.
