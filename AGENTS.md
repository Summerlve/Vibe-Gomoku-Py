# Gomoku Game - Agent Guidelines

## Project Overview

Gomoku (Five in a Row) is a console-based two-player strategy game with an AI opponent option. Built in Python 3, the project contains the main game implementation and unit tests.

## Build / Lint / Test Commands

### Running Tests

Run all tests:
```bash
python test_gomoku.py
```

Run a single test by importing the test module and calling the desired function:
```bash
python - <<'PY'
from test_gomoku import test_is_valid_move
try:
    test_is_valid_move()
    print('✓ test_is_valid_move passed')
except AssertionError as e:
    print('❌ test_is_valid_move failed:', e)
PY
```

### Running the Game

```bash
python gomoku.py
```

This launches the game menu allowing play mode selection (2-player local vs Human vs AI).

### Linting & Type Checking (Optional)

No linting is configured. To add it:
```bash
pip install flake8 black mypy
flake8 gomoku.py test_gomoku.py
black gomoku.py test_gomoku.py
mypy gomoku.py test_gomoku.py
```

## Code Style Guidelines

### General Structure

- **File organization**: Single-file modules; `gomoku.py` contains the `Gomoku` class and game functions
- **Line length**: No strict limit, but keep under 88 chars where reasonable
- **Imports**: Standard library only (sys, time); placed at top of file after docstring
- **Blank lines**: One for top-level definitions, two between major functions/classes

### Naming Conventions

- **Classes**: PascalCase (e.g., `Gomoku`)
- **Functions**: snake_case (e.g., `is_valid_move`, `check_win`, `parse_input`)
- **Variables**: snake_case (e.g., `board`, `current_player`, `move_history`)
- **Constants**: UPPER_CASE is acceptable (e.g., `size` values), but not strictly enforced
- **Private methods**: single leading underscore (e.g., `_internal_logic_helper`)

### Docstrings

- Use triple double quotes `"""`
- Follow the format: one-line summary for short methods, multi-line description for complex ones
- Do not document trivial getter/setter methods
- Example:
```python
def is_valid_move(self, row: int, col: int) -> bool:
    """Check if move is within bounds and cell is empty."""
    return (0 <= row < self.size and
            0 <= col < self.size and
            self.board[row][col] == 0)
```

### Type Hints

Type hints are recommended for all public methods and complex logic.
- Use basic types (`int`, `str`, `bool`, `float`)
- Hint return values for all methods
- Use `list`, `tuple`, `dict` for collections (Python 3.9+)
- Example: `def method(self, param: int) -> bool:`

### Indentation & Formatting

- **Indentation**: 4 spaces (no tabs)
- **Operator spacing**: Spaces around binary operators (`=`, `==`, `+`, `and`, `or`)
- **Line breaks**: Break after binary operators, keep one operator per line for long conditions
- **List/dict literals**: Spaces after commas: `[0 for _ in range(size)]`

### Error Handling

The codebase uses simple error handling patterns:
- **Validation methods return False/None** rather than raising exceptions (e.g., `is_valid_move`, `parse_input`)
- **Assertions** used in tests to verify conditions
- **Early returns** for guard clauses when possible
- No try/except blocks in current implementation

### Comments

- Use inline comments with `#` for non-obvious logic
- Leave a blank line before multi-line comments
- Document the "why" not the "what"
- Example:
```python
# Check for immediate win and block opponent
block_move = self.check_immediate_win(opp)
```

### Testing Style

Tests are self-contained functions named `test_<functionality>` in `test_gomoku.py`:
- Functions are standalone (no `setUp`/`tearDown`)
- Use `assert` for assertions with descriptive messages
- Print `✓ test_name passed` on success
- Group tests by functionality
- Wrap test suite in `try/except AssertionError` for graceful failure reporting

Example:
```python
def test_is_valid_move():
    """Test valid/invalid move detection"""
    g = Gomoku()
    assert g.is_valid_move(0, 0) == True
    assert g.is_valid_move(-1, 0) == False
    print("✓ test_is_valid_move passed")
```

### Game Logic Patterns

- **Board representation**: 2D list `[[0,0,...],...]]` where 0=empty, 1=Black, 2=White
- **Direction vectors**: Use tuples `(-1, 0)`, `(0, -1)`, `(-1, -1)`, `(-1, 1)` for checking
- **Minimax algorithm**: Alpha-beta pruning implemented recursively
- **Heuristic evaluation**: Score-based position evaluation (see `evaluate_position`)

### AI Implementation Notes

- Search depth: Configurable (currently `depth=2`)
- Move pruning: Only consider nearby moves (within distance 2 of last move)
- Immediate threats: Check for win/block moves before minimax
- Evaluation weights: Prioritize 5-in-a-row > 4-in-a-row > 3-in-a-row

## Miscellaneous

- Use `python -m pip install --upgrade pip` to keep pip current.
- The repo uses a very small footprint; no need for virtualenv unless you add external libraries.
- All build steps are executed from the project root; ensure the working directory is `/Users/summer9/Downloads/test`.

## End of Guidelines

Standard library only:
- `sys` - for `sys.exit()` and path manipulation
- `time` - for AI pause during game play

No external dependencies required.

