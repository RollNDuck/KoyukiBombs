from model import KoyukiModel
from view import KoyukiView
from common_types import Direction


class KoyukiController:
    """Controller for Koyuki and Bombs 12 game"""

    def __init__(self, model: KoyukiModel, view: KoyukiView):
        self.model = model
        self.view = view

    def run(self) -> None:
        """Main game loop"""
        # Display initial state (frame 0)
        self.view.display_frame(self.model.frame)
        self.view.display_grid(
            self.model.width,
            self.model.height,
            self.model.player,
            self.model.bombs
        )

        # Main game loop
        while not self.model.is_game_over:
            # Get player input
            user_input = self.view.get_input()

            # Map input to direction
            direction_map = {
                'w': Direction.UP,
                'a': Direction.LEFT,
                's': Direction.DOWN,
                'd': Direction.RIGHT,
                '': Direction.UP  # No movement (stay in place)
            }

            # Process movement
            if user_input == '':
                # Player stays in place - still a valid turn
                valid_move = True
            else:
                direction = direction_map[user_input]
                valid_move = self.model.move_player(direction)

            # Only advance game if move was valid
            if valid_move:
                # Tick the game (updates bombs, spawns new bombs, checks collisions)
                self.model.tick()

                # Display updated state
                self.view.display_frame(self.model.frame)
                self.view.display_grid(
                    self.model.width,
                    self.model.height,
                    self.model.player,
                    self.model.bombs
                )

        # Game over
        self.view.display_game_over()