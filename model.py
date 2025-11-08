import random
from common_types import Direction, ExplosionType, ExplosionRule, BombInfo, PlayerInfo


class SolidExplosion:
    """Solid diamond explosion - all cells within Manhattan distance r"""
    def get_explosion_coords(self, i: int, j: int, r: int) -> set[tuple[int, int]]:
        coords = set()
        for di in range(-r, r + 1):
            for dj in range(-r, r + 1):
                if abs(di) + abs(dj) <= r:
                    coords.add((i + di, j + dj))
        return coords


class HollowExplosion:
    """Hollow diamond explosion - cells at exactly Manhattan distance r"""
    def get_explosion_coords(self, i: int, j: int, r: int) -> set[tuple[int, int]]:
        coords = set()
        for di in range(-r, r + 1):
            for dj in range(-r, r + 1):
                if abs(di) + abs(dj) == r:
                    coords.add((i + di, j + dj))
        return coords


class Bomb:
    """Represents a bomb in the game"""
    def __init__(self, i: int, j: int, timer: int, radius: int, explosion_rule: ExplosionRule):
        self._i = i
        self._j = j
        self._full_timer = timer
        self._full_radius = radius
        self._current_timer = timer
        self._current_radius = 0
        self._explosion_rule = explosion_rule

    @property
    def i(self) -> int:
        return self._i

    @property
    def j(self) -> int:
        return self._j

    @property
    def full_timer(self) -> int:
        return self._full_timer

    @property
    def full_radius(self) -> int:
        return self._full_radius

    @property
    def current_timer(self) -> int:
        return self._current_timer

    @property
    def current_radius(self) -> int:
        return self._current_radius

    @property
    def is_done(self) -> bool:
        return self._current_radius == self._full_radius

    def tick(self) -> None:
        """Update bomb state for one frame"""
        if self._current_timer > 0:
            self._current_timer -= 1
        else:
            # Bomb is exploding - increase radius
            if self._current_radius < self._full_radius:
                self._current_radius += 1

    def get_explosion_coords(self) -> set[tuple[int, int]]:
        """Get coordinates affected by current explosion"""
        if self._current_timer > 0 or self._current_radius == 0:
            return set()
        return self._explosion_rule.get_explosion_coords(self._i, self._j, self._current_radius)


class Player:
    """Represents the player Joel"""
    def __init__(self, i: int, j: int):
        self._i = i
        self._j = j

    @property
    def i(self) -> int:
        return self._i

    @property
    def j(self) -> int:
        return self._j

    def move(self, di: int, dj: int, grid_width: int, grid_height: int) -> bool:
        """Move player by (di, dj) if within bounds"""
        new_i = self._i + di
        new_j = self._j + dj

        if 0 <= new_i < grid_height and 0 <= new_j < grid_width:
            self._i = new_i
            self._j = new_j
            return True
        return False

    def is_hit(self, bomb: BombInfo) -> bool:
        """Check if player is hit by bomb's explosion"""
        explosion_coords = bomb.get_explosion_coords()
        return (self._i, self._j) in explosion_coords


class KoyukiModel:
    """Main game model for Koyuki and Bombs 12"""

    @classmethod
    def make(cls, n: int, bomb_gap: int, bomb_radius: int, max_timer: int, variant: ExplosionType) -> 'KoyukiModel':
        """Factory method to create KoyukiModel"""
        explosion_rule = SolidExplosion() if variant == ExplosionType.SOLID else HollowExplosion()
        return cls(n, n, bomb_gap, bomb_radius, max_timer, explosion_rule)

    def __init__(self, width: int, height: int, bomb_gap: int, bomb_radius: int,
                 max_timer: int, explosion_rule: ExplosionRule):
        self._width = width
        self._height = height
        self._bomb_gap = bomb_gap
        self._bomb_radius = bomb_radius
        self._max_timer = max_timer
        self._explosion_rule = explosion_rule

        self._frame = 0
        self._player = Player(height // 2, width // 2)
        self._bombs: list[Bomb] = []
        self._game_over = False

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    @property
    def frame(self) -> int:
        return self._frame

    @property
    def player(self) -> PlayerInfo:
        return self._player

    @property
    def bombs(self) -> list[BombInfo]:
        return self._bombs

    @property
    def is_game_over(self) -> bool:
        return self._game_over

    def move_player(self, direction: Direction) -> bool:
        """Move player in the given direction"""
        if self._game_over:
            return False

        di, dj = direction.value
        return self._player.move(di, dj, self._width, self._height)

    def tick(self) -> None:
        """Advance game by one frame"""
        self._frame += 1

        # Update all bombs
        for bomb in self._bombs:
            bomb.tick()

        # Spawn new bomb if it's time
        if self._frame % self._bomb_gap == 0:
            self.place_random_bomb(self._max_timer, self._bomb_radius)

        # Remove bombs that are done exploding
        self._bombs = [bomb for bomb in self._bombs if not bomb.is_done]

        # Check if player is hit
        for bomb in self._bombs:
            if self._player.is_hit(bomb):
                self._game_over = True
                break

    def place_random_bomb(self, max_timer: int, bomb_radius: int) -> bool:
        """Place a bomb at a random location"""
        # Get all occupied positions
        occupied = {(self._player.i, self._player.j)}
        for bomb in self._bombs:
            occupied.add((bomb.i, bomb.j))

        # Check if grid is full
        if len(occupied) >= self._width * self._height:
            return False

        # Find random unoccupied position
        attempts = 0
        max_attempts = 100
        while attempts < max_attempts:
            i = random.randint(0, self._height - 1)
            j = random.randint(0, self._width - 1)

            if (i, j) not in occupied:
                timer = random.randint(1, max_timer)
                return self.place_bomb(i, j, timer, bomb_radius)

            attempts += 1

        return False

    def place_bomb(self, i: int, j: int, timer: int, radius: int) -> bool:
        """Place a bomb at specific coordinates"""
        # Check bounds
        if not (0 <= i < self._height and 0 <= j < self._width):
            return False

        # Check if player is at this position
        if i == self._player.i and j == self._player.j:
            return False

        # Place the bomb
        bomb = Bomb(i, j, timer, radius, self._explosion_rule)
        self._bombs.append(bomb)
        return True


# Alias for backward compatibility with koyuki.py
BombType = ExplosionType