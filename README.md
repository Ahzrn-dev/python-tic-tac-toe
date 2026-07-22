# Python Tic-Tac-Toe

A command-line Tic-Tac-Toe game built with Python, featuring a clean object-oriented design, input validation, and unit tests.

## Features

- Two-player gameplay
- Interactive command-line interface
- Input validation
- Win detection
- Draw detection
- Object-oriented design (OOP)
- Unit tests with pytest
- Clean and readable code

## Technologies

- Python 3
- Pytest

## Project Structure

```
python-tic-tac-toe/
│
├── src/
│   └── main.py
│
├── tests/
│   └── test_main.py
│
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Ahzrn-dev/python-tic-tac-toe.git
cd python-tic-tac-toe
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python src/main.py
```

Example:

```
--- Tic-Tac-Toe ---

Position guide:

 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9

Player X, choose a position (1-9):
```

## Running Tests

```bash
pytest
```

or

```bash
python -m pytest -v
```

## Example Test Output

```
============================= test session starts =============================

collected 9 items

9 passed

============================== 9 passed ==============================
```

## Future Improvements

- Single-player mode with AI
- Multiple difficulty levels
- Score tracking
- Colored terminal output
- Graphical user interface (Tkinter or Pygame)
- Online multiplayer support

## License

This project is licensed under the MIT License.
