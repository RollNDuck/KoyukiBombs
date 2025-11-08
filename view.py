from common_types import BombInfo, PlayerInfo


class KoyukiView:
    def display_frame(self, frame: int):
        print()
        print(f"Frame: {frame}")

    def display_grid(
        self,
        width: int,
        height: int,
        player: PlayerInfo,
        bombs: list[BombInfo],
    ) -> None:
        # Create grid
        grid = [['.' for _ in range(width)] for _ in range(height)]

        # Mark explosion cells (lowest priority)
        for bomb in bombs:
            explosion_coords = bomb.get_explosion_coords()
            for ei, ej in explosion_coords:
                if 0 <= ei < height and 0 <= ej < width:
                    grid[ei][ej] = 'X'

        # Mark bomb positions with timers (higher priority)
        for bomb in bombs:
            if bomb.current_timer > 0:
                grid[bomb.i][bomb.j] = str(bomb.current_timer)

        # Mark player position (highest priority)
        grid[player.i][player.j] = 'P'

        # Print grid
        for row in grid:
            print(' '.join(row))
        print()

    def display_game_over(self):
        print("Game over!")

    def get_input(self):
        while True:
            inp = input("Move: ").lower()
            if inp in {"w", "a", "s", "d", ""}:
                return inp