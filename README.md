# Python Sudoku (Console Version)

A fully functional, console-based Sudoku game written in Python.  
Players can fill in numbers, overwrite mistakes, and complete puzzles without restrictive move validation — allowing for a more authentic Sudoku experience.  
Original puzzle numbers are displayed in **blue**, player inputs in **green**, and mistakes in **red** for visual clarity.

---

## 🎮 Features
- **Authentic gameplay** – no forced move validation, so mistakes can happen.
- **Colored output** using `colorama` to distinguish original clues, player moves, and errors.
- **Coordinate-based input** – rows entered as letters (A–I), columns as numbers (1–9).
- **Translator function** to map user input into board array indices.
- **Puzzle loading system** – ready for integration with JSON puzzle libraries or APIs.
- **Single puzzle** included by default; easily expandable.

---

## 🖥️ Example Gameplay
```
   1  2  3   4  5  6   7  8  9
A  5  3  . | .  7  . | .  .  .
B  6  .  . | 1  9  5 | .  .  .
C  .  9  8 | .  .  . | .  6  .
...
```
Blue = original puzzle  
Green = user input  
Red = invalid/mistaken entries

---

## ⚙️ Installation & Running
1. **Clone the repository**:
   ```bash
   git clone https://github.com/Vader941/python-sudoku.git
   cd python-sudoku
   ```
2. **Install dependencies**:
   ```bash
   pip install colorama
   ```
3. **Run the game**:
   ```bash
   python main.py
   ```

---

## 🛠️ Tech Stack
- **Python 3.x**
- **colorama** (for terminal colors)
- **JSON** (future puzzle storage)

---

## 🚀 Future Improvements
- JSON puzzle library with multiple difficulty levels.
- Puzzle generator option.
- Puzzle-solving validator.
- Save/resume feature.

---

## 📜 License
This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
