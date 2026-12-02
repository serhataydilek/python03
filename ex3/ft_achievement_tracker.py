import random

ACHIEVEMENTS = [
    "Boss Slayer",
    "Master Explorer",
    "Survivor",
    "Treasure Hunter",
    "Speed Runner",
    "Strategist",
    "World Savior",
    "Crafting Genius",
    "Untouchable",
    "Unstoppable",
    "First Steps",
    "Sharp Mind",
    "Collector Supreme",
    "Hidden Path Finder"
]


def gen_player_achievements() -> set[str]:
    achievement_count = random.randint(1, len(ACHIEVEMENTS))
    selected_achievement = random.sample(ACHIEVEMENTS, achievement_count)
    return set(selected_achievement)


def ft_achievement_tracker() -> None:
    print("=== Achievement Tracker System ===")
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    earned_achievements = alice.union(bob, charlie, dylan)
    print(f"\nAll distinct achievements: {earned_achievements}")

    common_achievements = alice.intersection(bob, charlie, dylan)
    print(f"\nCommon achievements: {common_achievements}")

    only_alice = alice.difference(bob, charlie, dylan)
    print(f"Only Alice has: {only_alice}")
    only_bob = bob.difference(alice, charlie, dylan)
    print(f"Only Bob has: {only_bob}")
    only_charlie = charlie.difference(alice, bob, dylan)
    print(f"Only Charlie has: {only_charlie}")
    only_dylan = dylan.difference(alice, bob, charlie)
    print(f"Only Dylan has: {only_dylan}")

    all_achievements = set(ACHIEVEMENTS)

    missing_alice = all_achievements.difference(alice)
    print(f"Alice is missing: {missing_alice}")
    missing_bob = all_achievements.difference(bob)
    print(f"Bob is missing: {missing_bob}")
    missing_charlie = all_achievements.difference(charlie)
    print(f"Charlie is missing: {missing_charlie}")
    missing_dylan = all_achievements.difference(dylan)
    print(f"Dylan is missing: {missing_dylan}")


if __name__ == "__main__":
    ft_achievement_tracker()
