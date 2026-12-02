# Golf Tournament Scorer
# BTE320 Pair-Programming Project
#
# Beginning: Player and Course classes (the course stores the par for each hole)
# Middle:    enter scores hole by hole and show a running total
# End:       a sorted leaderboard and pandas stats for each hole

import pandas as pd


# ---------------------------------------------------------------
# PART 1: CLASSES
# ---------------------------------------------------------------

class Course:
    def __init__(self, name, pars):
        self.name = name        # name of the golf course
        self.pars = pars        # list of pars, one per hole: pars[0] is hole 1

    def get_par(self, hole):
        # hole numbers start at 1, but list indexes start at 0
        return self.pars[hole - 1]

    def total_par(self):
        return sum(self.pars)

    def __len__(self):
        # len(course) gives the number of holes
        return len(self.pars)

    def __str__(self):
        return self.name + " (" + str(len(self)) + " holes, par " + str(self.total_par()) + ")"


class Player:
    def __init__(self, name):
        self.name = name
        self.scores = []        # strokes on each hole, filled in as we play

    def add_score(self, strokes):
        # a golfer needs at least 1 stroke on a hole
        if strokes < 1:
            raise ValueError("Score must be at least 1")
        self.scores.append(strokes)

    def get_total(self):
        # total strokes used for the leaderboard
        return sum(self.scores)

    def to_par(self, course):
        # compare strokes to par for the holes played so far
        # (uses real strokes, so the handicap does not change this)
        par_so_far = sum(course.pars[:len(self.scores)])
        return sum(self.scores) - par_so_far

    def __str__(self):
        return self.name


class AmateurPlayer(Player):
    # An amateur is a Player with a handicap.
    # Their leaderboard total is strokes minus handicap (the "net" score).
    def __init__(self, name, handicap):
        super().__init__(name)          # run Player's constructor first
        self.handicap = handicap

    def get_total(self):
        # overrides Player.get_total (polymorphism)
        return sum(self.scores) - self.handicap

    def __str__(self):
        return self.name + " (hcp " + str(self.handicap) + ")"


# ---------------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------------

def format_to_par(number):
    # golf style: +3 over par, E for even, -2 under par
    if number > 0:
        return "+" + str(number)
    elif number == 0:
        return "E"
    else:
        return str(number)


def ask_for_int(prompt):
    # keep asking until the user types a whole number
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def bubble_sort_players(players):
    # bubble sort from class: lowest total moves to the front
    n = len(players)
    for i in range(n):
        already_sorted = True
        for j in range(n - i - 1):
            if players[j].get_total() > players[j + 1].get_total():
                players[j], players[j + 1] = players[j + 1], players[j]
                already_sorted = False
        if already_sorted:
            break
    return players


# ---------------------------------------------------------------
# PART 2: SET UP THE TOURNAMENT
# ---------------------------------------------------------------

def make_course():
    # a 9-hole course so typing scores does not take too long
    return Course("Bryant Pines", [4, 3, 5, 4, 4, 3, 4, 5, 4])


def make_players_by_typing():
    players = []
    count = ask_for_int("How many players? ")
    for i in range(count):
        name = input("Name of player " + str(i + 1) + ": ")
        handicap = ask_for_int("Handicap for " + name + " (0 if none): ")
        if handicap > 0:
            players.append(AmateurPlayer(name, handicap))
        else:
            players.append(Player(name))
    return players


def make_sample_players():
    return [Player("Ana"), Player("Ben"), AmateurPlayer("Cole", 4), Player("Dee")]


# sample scores: one list per player, one number per hole
SAMPLE_SCORES = {
    "Ana":  [4, 3, 6, 4, 5, 3, 4, 5, 4],
    "Ben":  [5, 4, 5, 4, 4, 2, 5, 6, 4],
    "Cole": [5, 4, 6, 5, 5, 4, 4, 6, 5],
    "Dee":  [4, 3, 5, 3, 4, 3, 5, 5, 4],
}


# ---------------------------------------------------------------
# PART 3: PLAY THE ROUND, HOLE BY HOLE
# ---------------------------------------------------------------

def get_score(player, hole):
    # keep asking until the score is a valid number (1 or more)
    while True:
        try:
            strokes = int(input("  " + player.name + ", strokes on hole " + str(hole) + ": "))
            player.add_score(strokes)       # raises ValueError if strokes < 1
            return
        except ValueError:
            print("  Invalid score. Enter a whole number of 1 or more.")


def play_round(course, players, use_sample):
    for hole in range(1, len(course) + 1):
        print()
        print("Hole", hole, "- Par", course.get_par(hole))

        for player in players:
            if use_sample:
                player.add_score(SAMPLE_SCORES[player.name][hole - 1])
            else:
                get_score(player, hole)

        # running total after this hole
        for player in players:
            print(f"  {player.name}: {player.scores[hole - 1]} on this hole, "
                  f"total {sum(player.scores)} ({format_to_par(player.to_par(course))})")


# ---------------------------------------------------------------
# PART 4: LEADERBOARD AND PANDAS STATS
# ---------------------------------------------------------------

def print_leaderboard(course, players):
    ranked = bubble_sort_players(players)
    print()
    print("===== LEADERBOARD (amateurs use net score) =====")
    position = 1
    for player in ranked:
        print(f"{position}. {player}: {player.get_total()} "
              f"({format_to_par(player.get_total() - course.total_par())})")
        position = position + 1


def make_scores_table(course, players):
    # one row per hole, one column per player
    data = {}
    for player in players:
        data[player.name] = player.scores

    holes = []
    for hole in range(1, len(course) + 1):
        holes.append("Hole " + str(hole))

    return pd.DataFrame(data, index=holes)


def make_hole_stats(course, scores_df):
    # one row per hole: par, average, best and worst score
    pars, averages, bests, worsts, vs_par = [], [], [], [], []

    hole = 1
    for label, row in scores_df.iterrows():
        scores = row.tolist()               # every player's score on this hole
        par = course.get_par(hole)
        average = round(sum(scores) / len(scores), 2)
        pars.append(par)
        averages.append(average)
        bests.append(min(scores))
        worsts.append(max(scores))
        vs_par.append(round(average - par, 2))
        hole = hole + 1

    stats = pd.DataFrame({"Par": pars, "Average": averages, "Best": bests,
                          "Worst": worsts, "Avg vs Par": vs_par},
                         index=scores_df.index)
    return stats


def print_stats(course, players):
    scores_df = make_scores_table(course, players)
    print()
    print("===== SCORECARD (strokes) =====")
    print(scores_df)

    stats = make_hole_stats(course, scores_df)
    print()
    print("===== STATS PER HOLE =====")
    print(stats)

    print()
    print("Holes that played over par on average:")
    print(stats[stats["Avg vs Par"] > 0])


# ---------------------------------------------------------------
# MAIN PROGRAM
# ---------------------------------------------------------------

def main():
    print("Welcome to the Golf Tournament Scorer!")
    course = make_course()
    print("Course:", course)

    print()
    print("1 = Type in scores yourself")
    print("2 = Use sample data")
    choice = input("Choose 1 or 2: ")

    if choice == "1":
        use_sample = False
        players = make_players_by_typing()
    else:
        use_sample = True
        players = make_sample_players()

    play_round(course, players, use_sample)
    print_leaderboard(course, players)
    print_stats(course, players)


if __name__ == "__main__":
    main()
