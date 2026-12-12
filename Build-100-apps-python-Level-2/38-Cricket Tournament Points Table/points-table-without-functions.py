
# Cricket Tournament Points Table

# Settings (constants)
MIN_TEAMS = 3
MAX_TEAMS = 6
WIN_POINTS = 2
TIE_POINTS = 1

print("----- COLONY CRICKET TOURNAMENT -----")

# Number of teams
while True:
    try:
        count = int(input("Number of teams (3-6): "))
        if MIN_TEAMS <= count <= MAX_TEAMS:
            break
        print("Please enter 3 to 6.")
    except ValueError:
        print("Please enter a whole number.")

# Team names (not empty, not repeated)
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

# A record for each team
table = {}
for team in teams:
    table[team] = {"played": 0, "won": 0, "lost": 0, "tied": 0, "points": 0, "form": []}

# Fixtures: every team plays every other team once
fixtures = []
for i in range(len(teams)):
    for j in range(i + 1, len(teams)):
        fixtures.append((teams[i], teams[j]))

print("\nFIXTURES (", len(fixtures), "matches )")
number = 1
for match in fixtures:
    print("  Match", number, ":", match[0], "vs", match[1])
    number = number + 1

# Play the league matches
ties = 0
number = 1
for match in fixtures:
    team_a = match[0]
    team_b = match[1]

    print("\nMatch", number, ":", team_a, "vs", team_b)
    while True:
        result = input("  Result (1 = " + team_a + " won, 2 = " + team_b + " won, 3 = tie/no result): ").strip()
        if result in ["1", "2", "3"]:
            break
        print("  Please type 1, 2 or 3.")

    table[team_a]["played"] = table[team_a]["played"] + 1
    table[team_b]["played"] = table[team_b]["played"] + 1

    if result == "1":
        winner = team_a
        loser = team_b
    elif result == "2":
        winner = team_b
        loser = team_a
    else:
        winner = ""

    if winner == "":
        ties = ties + 1
        for team in [team_a, team_b]:
            table[team]["tied"] = table[team]["tied"] + 1
            table[team]["points"] = table[team]["points"] + TIE_POINTS
            table[team]["form"].append("T")
        print("  Tie / No result. 1 point each.")
    else:
        table[winner]["won"] = table[winner]["won"] + 1
        table[winner]["points"] = table[winner]["points"] + WIN_POINTS
        table[winner]["form"].append("W")
        table[loser]["lost"] = table[loser]["lost"] + 1
        table[loser]["form"].append("L")
        print(" ", winner, "won! +2 points")

    number = number + 1


# Sort: more points first, then more wins, then name (A to Z)
standings = sorted(teams, key=lambda t: (-table[t]["points"], -table[t]["won"], t.lower()))

# Points table
width = 0
for team in teams:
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

# Most wins in the league (there can be more than one team)
most_wins = 0
for team in teams:
    if table[team]["won"] > most_wins:
        most_wins = table[team]["won"]

most_wins_teams = []
for team in teams:
    if table[team]["won"] == most_wins:
        most_wins_teams.append(team)

print("\nMatches Played:", len(fixtures), "| Ties / No Results:", ties)
print("Most Wins:", ", ".join(most_wins_teams), "(", most_wins, "wins )")

# The final: top 2 teams
finalist_1 = standings[0]
finalist_2 = standings[1]

print("\n========== THE FINAL ==========")
print(finalist_1, "vs", finalist_2)

while True:
    result = input("Final result (1 = " + finalist_1 + " won, 2 = " + finalist_2 + " won): ").strip()
    if result == "1" or result == "2":
        break
    print("A final cannot be a tie - they play a Super Over! Type 1 or 2.")

if result == "1":
    champion = finalist_1
    runner_up = finalist_2
else:
    champion = finalist_2
    runner_up = finalist_1

print("\n🏆 CHAMPIONS:", champion.upper(), "🏆")
print("Runners-up:", runner_up)
