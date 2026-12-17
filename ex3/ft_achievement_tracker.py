import random


ACHIEVEMENTS: list[str] = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector ",
    "Sharp Mind",
    "Boss Slayer",
    "Untouchable",
    "Hidden Path Finder",
    "own Exclusive",
    "jack Exclusive",
    "Exclusive",
    "Mission Done",
]


def gen_player_achievements() -> set[str]:
    number = random.randint(5, 9)
    selected = random.sample(ACHIEVEMENTS, number)
    return set(selected)


def main() -> None:
    print("=== Achievement Tracker System ===")
    players = ["own", "jack", "omar", "Dylan"]
    player_achievements: dict[str, set[str]] = {}

    for player in players:
        achievements = gen_player_achievements()
        achievements.add("Untouchable")
        achievements.add(f"{player} Exclusive")
        player_achievements[player] = achievements
        print(f"Player {player}: {achievements}")

    all_distinct: set[str] = set()
    for achievements in player_achievements.values():
        all_distinct = all_distinct.union(achievements)

    common = set.intersection(*player_achievements.values())

    print(f"All distinct achievements: {all_distinct}")
    print(f"Common achievements: {common}")

    for player in players:
        other_achievements: set[str] = set()

        for other_player in players:
            if other_player != player:
                other_achievements = other_achievements.union(
                    player_achievements[other_player]
                )

        only_player = player_achievements[player].difference(
            other_achievements
        )
        print(f"Only {player} has: {only_player}")

    all_possible = set(ACHIEVEMENTS)

    for player in players:
        missing = all_possible.difference(player_achievements[player])
        print(f"{player} is missing: {missing}")


if __name__ == "__main__":
    main()
