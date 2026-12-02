# Golf Tournament Scorer

A BTE320 pair-programming project. It scores a 9-hole golf tournament, shows a running total after every hole, prints a sorted leaderboard, and uses pandas to show stats for each hole.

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
| 1. Classes | `Course` stores the name and the par for each hole. `Player` stores a name and a list of scores. `AmateurPlayer` is a child of `Player` with a handicap, and it overrides `get_total()` to return the net score. | Classes, `__init__`, `__str__`, `__len__`, inheritance, `super()`, polymorphism |
| 2. Setup | Builds the course and the players, either from typed input or from sample data. | `input()`, lists, dictionaries |
| 3. Play the round | Goes hole by hole, asks each player for their strokes, and prints a running total and score to par. Bad input (letters, 0, negative numbers) is caught and the user is asked again. | `for` and `while` loops, `try` / `except`, `raise ValueError` |
| 4. Results | Sorts players with bubble sort (lowest score wins) and prints the leaderboard. Builds a pandas DataFrame of the scorecard, then a second DataFrame with par, average, best, worst and average vs. par for each hole, and filters the holes that played over par. | Bubble sort, `pd.DataFrame`, `iterrows()`, `tolist()`, filtering |

## Example output (sample data)

```
===== LEADERBOARD (amateurs use net score) =====
1. Dee: 36 (E)
2. Ana: 38 (+2)
3. Ben: 39 (+3)
4. Cole (hcp 4): 40 (+4)

===== STATS PER HOLE =====
        Par  Average  Best  Worst  Avg vs Par
Hole 1    4     4.50     4      5        0.50
Hole 2    3     3.50     3      4        0.50
...
```

## Golf terms

- **Par**: the expected number of strokes for a hole.
- **To par**: strokes minus par. `+2` is two over, `E` is even, `-1` is one under.
- **Handicap**: strokes taken off an amateur's total to make the game fair. Total minus handicap is the **net** score.

## Files

- `golf_scorer.py`: the full program
- `golf_scorer.ipynb`: the same code split into Colab cells
