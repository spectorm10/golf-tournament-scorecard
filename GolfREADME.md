# Golf Tournament Scorer

A BTE320 pair-programming project. It scores a 9-hole golf match between Michael and Aidan (sample data), or any players you type in, shows a running total after every hole, prints a sorted leaderboard, and uses pandas to show a scorecard table.

## How to run

**On your computer:**

```
pip install pandas
python golf_scorer.py
```

**In Google Colab:** upload `golf_scorer.ipynb` and run the cells from top to bottom.

When it starts, type `1` to enter scores yourself or `2` to use the built-in sample data.

## How the program works

| Part | What happens | Course topics used |
|------|--------------|--------------------|
| 1. Classes | `Course` stores the name and the par for each hole. `Player` stores a name and a list of scores. | Classes, `__init__`, `__str__`, `__len__` |
| 2. Setup | Builds the course and the players, either from typed input or from sample data. | `input()`, lists, dictionaries |
| 3. Play the round | Goes hole by hole, asks each player for their strokes, and prints a running total and score to par. Bad input (letters, 0, negative numbers) is caught and the user is asked again. | `for` and `while` loops, `try` / `except`, `raise ValueError` |
| 4. Results | Sorts players with bubble sort (lowest score wins) and prints the leaderboard. Builds a pandas DataFrame scorecard (one row per hole, one column per player) and prints it. | Bubble sort, `pd.DataFrame` |

## Example output (sample data)

```
===== LEADERBOARD =====
1. Michael: 38 (+2)
2. Aidan: 41 (+5)

===== SCORECARD (strokes) =====
        Michael  Aidan
Hole 1        4      5
Hole 2        3      4
...
```

## Golf terms

- **Par**: the expected number of strokes for a hole.
- **To par**: strokes minus par. `+2` is two over, `E` is even, `-1` is one under.

## Files

- `golf_scorer.py`: the full program
- `golf_scorer.ipynb`: the same code split into Colab cells
