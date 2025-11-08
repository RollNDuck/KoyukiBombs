import sys
from argparse import ArgumentParser
from model import KoyukiModel, BombType
from view import KoyukiView
from controller import KoyukiController

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("-e", "--explosion", help="Explosion type: solid or hollow", required=True)
    parser.add_argument("-n", "--n", help="Grid size (must be positive integer)", required=True)
    parser.add_argument("-g", "--gap", help="Frames between explosions (must be positive integer)", required=True)
    parser.add_argument("-mr", "--bomb_radius", help="Max radius for random bomb (must be positive integer)", required=True)
    parser.add_argument("-mt", "--max_timer", help="Max timer countdown for random bomb (must be positive integer)", required=True)
    args = parser.parse_args()

    # check if valid arguments
    try:
        n = int(args.n)
        gap = int(args.gap)
        max_timer = int(args.max_timer)
        bomb_radius = int(args.bomb_radius)
        if n <= 0 or gap <= 0 or max_timer <= 0 or bomb_radius <= 0:
            raise ValueError
    except ValueError:
        print("Error: -n, -g, -mt, and -mr must be positive integers.")
        sys.exit(1)

    explosion_flag = args.explosion.lower().strip()
    match explosion_flag:
        case "solid":
            explosion_type = BombType.SOLID
        case "hollow":
            explosion_type = BombType.HOLLOW
        case _:
            print("Error: Invalid explosion type. Use 'solid' or 'hollow'.")
            sys.exit(1)

    # Initialize MVC
    model = KoyukiModel.make(n, gap, bomb_radius, max_timer, explosion_type)
    view = KoyukiView()
    controller = KoyukiController(model, view)
    controller.run()