"""Objects shared by the greenhouse story and the exploration menu."""
from dataclasses import dataclass, field


@dataclass
class Item:
    name: str
    description: str

    def use(self, player):
        """Each kind of supply implements its own effect."""
        raise NotImplementedError


class Fertilizer(Item):
    def use(self, player):
        player.resolve_choice(3, 0)
        player.inventory.remove(self)  # A single packet feeds one bed.
        return "You feed a struggling bed. +3 Garden Points."


class Damper(Item):
    def use(self, player):
        if player.damper_equipped:
            return "Your monitor damper is already fitted."
        player.damper_equipped = True
        return "Damper fitted. Each noisy decision now adds one fewer Noise Mark."


@dataclass
class Hazard:
    name: str

    def apply(self, player):
        raise NotImplementedError


class Vine(Hazard):
    def apply(self, player):
        player.resolve_choice(-2, 0)
        return "A vine kinks the irrigation line. -2 Garden Points."


class Flowers(Hazard):
    def apply(self, player):
        before = player.noise_marks
        player.resolve_choice(0, 1)
        return f"The listening flowers stir. Noise +{player.noise_marks - before}."


@dataclass
class Location:
    name: str
    description: str
    items: list = field(default_factory=list)
    hazard: Hazard = None
    visited: bool = False
    completed: bool = False
    exits: dict = field(default_factory=dict)

    def enter(self, player, rng):
        player.location = self
        # Roll only on first entry so walking back never repeats a hazard.
        first_visit = not self.visited
        self.visited = True
        if first_visit and self.hazard and rng.random() < 0.5:
            print(self.hazard.apply(player))


@dataclass
class Player:
    name: str
    # Initialize the user's Garden Points and Noise Marks.
    garden_points: int = 50
    noise_marks: int = 0
    location: Location = None
    inventory: list = field(default_factory=list)
    damper_equipped: bool = False

    def resolve_choice(self, points, noise):
        self.garden_points += points
        # Equipment reduces new disturbances. It cannot erase past mistakes.
        if self.damper_equipped:
            noise = max(0, noise - 1)
        self.noise_marks += noise

    def take(self, item):
        # Move the same object between containers so it cannot be collected twice.
        self.location.items.remove(item)
        self.inventory.append(item)
