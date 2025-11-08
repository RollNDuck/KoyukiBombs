"""
Protocols module - defines interfaces for game components.
This follows the Open-Closed Principle (OCP) by allowing new implementations
without modifying existing code.
"""
from typing import Protocol


class ExplosionRule(Protocol):
    """Protocol for different explosion patterns"""
    def get_explosion_coords(self, i: int, j: int, r: int) -> set[tuple[int, int]]:
        """
        Calculate explosion coordinates for a given position and radius.

        Args:
            i: Row coordinate of explosion center
            j: Column coordinate of explosion center
            r: Explosion radius

        Returns:
            Set of (i, j) tuples representing affected cells
        """
        ...


class BombInfo(Protocol):
    """Protocol for bomb information and behavior"""

    @property
    def i(self) -> int:
        """Row position of the bomb"""
        ...

    @property
    def j(self) -> int:
        """Column position of the bomb"""
        ...

    @property
    def full_timer(self) -> int:
        """Initial countdown duration (never changes after creation)"""
        ...

    @property
    def full_radius(self) -> int:
        """Maximum explosion radius (never changes after creation)"""
        ...

    @property
    def current_timer(self) -> int:
        """Remaining countdown before explosion starts"""
        ...

    @property
    def current_radius(self) -> int:
        """Current explosion radius (0 if not exploding yet)"""
        ...

    @property
    def is_done(self) -> bool:
        """True if bomb has finished exploding"""
        ...

    def tick(self) -> None:
        """Advance bomb state by one frame"""
        ...

    def get_explosion_coords(self) -> set[tuple[int, int]]:
        """Get currently affected coordinates by this bomb's explosion"""
        ...


class PlayerInfo(Protocol):
    """Protocol for player information and behavior"""

    @property
    def i(self) -> int:
        """Current row position of the player"""
        ...

    @property
    def j(self) -> int:
        """Current column position of the player"""
        ...

    def move(self, di: int, dj: int, grid_width: int, grid_height: int) -> bool:
        """
        Attempt to move player by (di, dj).

        Args:
            di: Row displacement
            dj: Column displacement
            grid_width: Width of the game grid
            grid_height: Height of the game grid

        Returns:
            True if move was valid and executed, False otherwise
        """
        ...

    def is_hit(self, bomb: BombInfo) -> bool:
        """
        Check if player is hit by a bomb's explosion.

        Args:
            bomb: The bomb to check against

        Returns:
            True if player position overlaps with bomb explosion
        """
        ...