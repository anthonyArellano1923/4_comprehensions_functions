matches = [
    {
        "home_team": "Bolivia",
        "away_team": "Uruguay",
        "home_team_score": 3,
        "away_team_score": 1,
        "home_team_result": "Win",
    },
    {
        "home_team": "Brazil",
        "away_team": "Mexico",
        "home_team_score": 1,
        "away_team_score": 1,
        "home_team_result": "Draw",
    },
    {
        "home_team": "Ecuador",
        "away_team": "Venezuela",
        "home_team_score": 5,
        "away_team_score": 0,
        "home_team_result": "Win",
    },
]

print(matches)
print(len(matches))

new_list = list(filter(lambda item: item["home_team_result"] == "Win", matches))
"""La HOF recorre todos los elementos del diccionario y verifca si home_team_result es 'win'."""

print("Total matches")
for match in matches:
    print(match)
print(len(matches))

print("Filtered matches")
for match in new_list:
    print(new_list)
print(len(new_list))
