
# Cricket Tournament Points Table Using Functions

# Settings (constants)
MIN_TEAMS = 3
MAX_TEAMS = 6
WIN_POINTS = 2
TIE_POINTS = 1


def get_team_count():
    while True:
        try:
            count = int(input("Number of teams (3-6): "))
            if MIN_TEAMS <= count <= MAX_TEAMS:
                return count
            print("Please enter 3 to 6.")
        except ValueError:
            print("Please enter a whole number.")


def get_teams(count):

    # Team names: not empty, not repeated
    teams = []
    for i in range(1, count + 1):
        while True:
            name = input("Team " + str(i) + " name: ").strip()
            if name == "":
                print("Name cannot be empty.")
            elif name.lower() in [team.lower() for team in teams]:
                print("This team is already added.")
            else:
                break
        teams.append(name)
    return teams


def create_table(teams):

    # A record for each team
    table = {}
    for team in teams:
        table[team] = {"played": 0, "won": 0, "lost": 0, "tied": 0, "points": 0, "form": []}
    return table


def make_fixtures(teams):

    # Every team plays every other team once
    fixtures = []
    for i in range(len(teams)):
        for j in range(i + 1, len(teams)):
            fixtures.append((teams[i], teams[j]))
    return fixtures


def show_fixtures(fixtures):
    print("\nFIXTURES (", len(fixtures), "matches )")
    number = 1
    for match in fixtures:
        print("  Match", number, ":", match[0], "vs", match[1])
        number = number + 1


def get_result(question, allowed, error):
    while True:
        result = input(question).strip()
        if result in allowed:
            return result
        print(error)


def record_win(table, winner, loser):
    table[winner]["won"] = table[winner]["won"] + 1
    table[winner]["points"] = table[winner]["points"] + WIN_POINTS
    table[winner]["form"].append("W")
    table[loser]["lost"] = table[loser]["lost"] + 1
    table[loser]["form"].append("L")


def record_tie(table, team_a, team_b):
    for team in [team_a, team_b]:
        table[team]["tied"] = table[team]["tied"] + 1
        table[team]["points"] = table[team]["points"] + TIE_POINTS
        table[team]["form"].append("T")


def play_league(table, fixtures):

    # Returns the number of ties / no results
    ties = 0
    number = 1
    for match in fixtures:
        team_a = match[0]
        team_b = match[1]

        print("\nMatch", number, ":", team_a, "vs", team_b)
        result = get_result("  Result (1 = " + team_a + " won, 2 = " + team_b + " won, 3 = tie/no result): ",
                            ["1", "2", "3"], "  Please type 1, 2 or 3.")

        table[team_a]["played"] = table[team_a]["played"] + 1
        table[team_b]["played"] = table[team_b]["played"] + 1

        if result == "1":
            record_win(table, team_a, team_b)
            print(" ", team_a, "won! +2 points")
        elif result == "2":
            record_win(table, team_b, team_a)
            print(" ", team_b, "won! +2 points")
        else:
            record_tie(table, team_a, team_b)
            ties = ties + 1
            print("  Tie / No result. 1 point each.")

        number = number + 1
    return ties


def get_standings(teams, table):

    # More points first, then more wins, then name (A to Z)
    def sort_key(team):
        return (-table[team]["points"], -table[team]["won"], team.lower())

    return sorted(teams, key=sort_key)


def show_points_table(standings, table):

    width = 0
    for team in standings:
        if len(team) > width:
            width = len(team)
    width = width + 2

    print("\n========== POINTS TABLE ==========")
    print("Pos", "Team".ljust(width), " P  W  L  T  Pts  Form")

    position = 1
    for team in standings:
        record = table[team]
        print(str(position).rjust(3), team.ljust(width),
              str(record["played"]).rjust(2), str(record["won"]).rjust(2),
              str(record["lost"]).rjust(2), str(record["tied"]).rjust(2),
              str(record["points"]).rjust(4), " " + " ".join(record["form"]))
        position = position + 1


def find_most_wins(teams, table):

    # Returns the highest number of wins and ALL teams with that many
    most_wins = 0
    for team in teams:
        if table[team]["won"] > most_wins:
            most_wins = table[team]["won"]

    most_wins_teams = []
    for team in teams:
        if table[team]["won"] == most_wins:
            most_wins_teams.append(team)

    return most_wins, most_wins_teams


def play_final(finalist_1, finalist_2):

    # Returns the champion and the runner-up
    print("\n========== THE FINAL ==========")
    print(finalist_1, "vs", finalist_2)

    result = get_result("Final result (1 = " + finalist_1 + " won, 2 = " + finalist_2 + " won): ",
                        ["1", "2"], "A final cannot be a tie - they play a Super Over! Type 1 or 2.")

    if result == "1":
        return finalist_1, finalist_2
    return finalist_2, finalist_1


# Main Program

print("----- COLONY CRICKET TOURNAMENT -----")

count = get_team_count()
teams = get_teams(count)
table = create_table(teams)

fixtures = make_fixtures(teams)
show_fixtures(fixtures)

ties = play_league(table, fixtures)

standings = get_standings(teams, table)
show_points_table(standings, table)

most_wins, most_wins_teams = find_most_wins(teams, table)
print("\nMatches Played:", len(fixtures), "| Ties / No Results:", ties)
print("Most Wins:", ", ".join(most_wins_teams), "(", most_wins, "wins )")

champion, runner_up = play_final(standings[0], standings[1])

print("\n🏆 CHAMPIONS:", champion.upper(), "🏆")
print("Runners-up:", runner_up)
