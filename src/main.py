from game_engine import run_game
from ai_solver import solve_bfs, solve_dfs, solve_ucs


def main():
    run_game()

    print("\n==============================")
    print("AI SOLVING THE SAME ROOM")
    print("==============================")

    print("\nBFS Solution:")
    for step in solve_bfs():
        print(" -", step)

    print("\nDFS Solution:")
    for step in solve_dfs():
        print(" -", step)

    path, cost = solve_ucs()
    print(f"\nUCS Solution (cost = {cost}):")
    for step in path:
        print(" -", step)


if __name__ == "__main__":
    main()
