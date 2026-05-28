import random

# Board configuration
SNAKES = {
    97: 78,
    95: 56,
    88: 24,
    62: 19,
    48: 26,
    36: 6,
    32: 10,
    17: 4,
}

LADDERS = {
    4: 14,
    9: 31,
    20: 38,
    28: 84,
    40: 59,
    51: 67,
    63: 81,
    71: 91,
}

BOARD_SIZE = 100


def roll_dice():
    return random.randint(1, 6)


def get_new_position(current, roll):
    new_pos = current + roll
    if new_pos > BOARD_SIZE:
        return current  # Can't move beyond 100

    if new_pos in SNAKES:
        print(f"  🐍 Oh no! Snake at {new_pos}! Sliding down to {SNAKES[new_pos]}...")
        return SNAKES[new_pos]

    if new_pos in LADDERS:
        print(f"  🪜 Ladder at {new_pos}! Climbing up to {LADDERS[new_pos]}!")
        return LADDERS[new_pos]

    return new_pos


def print_board(positions, player_names):
    print("\n" + "=" * 61)
    print("  SNAKE AND LADDERS BOARD")
    print("=" * 61)

    for row in range(10, 0, -1):
        start = (row - 1) * 10 + 1
        cells = list(range(start, start + 10))
        if row % 2 == 0:
            cells = cells[::-1]  # Zigzag pattern

        row_str = ""
        for cell in cells:
            players_here = [
                player_names[i][0]
                for i, pos in enumerate(positions)
                if pos == cell
            ]
            snake_marker = "S" if cell in SNAKES else ""
            ladder_marker = "L" if cell in LADDERS else ""
            marker = snake_marker or ladder_marker or ""
            if players_here:
                marker = "".join(players_here)
            row_str += f"[{cell:02d}{marker:<1}]"
        print(row_str)

    print("=" * 61)

    # Legend
    print("\nBoard Legend:")
    print(f"  🐍 Snakes: {sorted(SNAKES.keys())}")
    print(f"  🪜 Ladders: {sorted(LADDERS.keys())}")
    print()


def show_snakes_and_ladders():
    print("\n📋 SNAKES (head → tail):")
    for head, tail in sorted(SNAKES.items(), reverse=True):
        print(f"   {head:3d} → {tail:3d}  (drop {head - tail} squares)")

    print("\n📋 LADDERS (bottom → top):")
    for bottom, top in sorted(LADDERS.items()):
        print(f"   {bottom:3d} → {top:3d}  (climb {top - bottom} squares)")
    print()


def get_num_players():
    while True:
        try:
            n = int(input("Enter number of players (2-4): "))
            if 2 <= n <= 4:
                return n
            print("Please enter a number between 2 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_player_names(num_players):
    names = []
    default_names = ["Alice", "Bob", "Charlie", "Diana"]
    for i in range(num_players):
        name = input(f"Enter name for Player {i + 1} (or press Enter for '{default_names[i]}'): ").strip()
        if not name:
            name = default_names[i]
        names.append(name)
    return names


def play_game():
    print("\n" + "🎲" * 30)
    print("    WELCOME TO SNAKE AND LADDERS!")
    print("🎲" * 30)
    print()

    show_snakes_and_ladders()

    num_players = get_num_players()
    player_names = get_player_names(num_players)
    positions = [0] * num_players
    turn_counts = [0] * num_players

    print(f"\n🎮 Starting game with {num_players} players: {', '.join(player_names)}")
    print("First to reach square 100 wins!\n")

    current_player = 0

    while True:
        name = player_names[current_player]
        pos = positions[current_player]

        print(f"--- {name}'s turn (currently at square {pos}) ---")
        input("Press Enter to roll the dice...")

        roll = roll_dice()
        print(f"  🎲 {name} rolled a {roll}!")

        new_pos = get_new_position(pos, roll)

        if new_pos == pos and pos + roll > BOARD_SIZE:
            print(f"  ⛔ Rolled too high — need {BOARD_SIZE - pos} or less. Stay at {pos}.")
        else:
            positions[current_player] = new_pos
            print(f"  ➡️  Moved from {pos} to {new_pos}")

        turn_counts[current_player] += 1

        if positions[current_player] == BOARD_SIZE:
            print(f"\n🏆 {'=' * 40}")
            print(f"   🎉 {name} WINS in {turn_counts[current_player]} turns! 🎉")
            print(f"{'=' * 42}\n")
            print("Final standings:")
            for i, player in enumerate(player_names):
                status = "🏆 WINNER" if i == current_player else f"Square {positions[i]}"
                print(f"  {player}: {status} ({turn_counts[i]} turns)")
            break

        current_player = (current_player + 1) % num_players
        print()

    play_again = input("\nPlay again? (y/n): ").strip().lower()
    if play_again == 'y':
        play_game()
    else:
        print("\nThanks for playing Snake and Ladders! 👋\n")


if __name__ == "__main__":
    play_game()