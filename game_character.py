"""

GameCharacter module — an OOP demo for my Python portfolio.

"""


class GameCharacter:
    
    """Represents a game character with health and attack power."""

    def __init__(self, name, health=100, power=10):
        self.name = name
        self.health = health
        self.power = power

    def attack(self, other):
        """Attack another character and reduce its health."""
        print(f"{self.name} attacks {other.name} for {self.power} damage!")
        other.health -= self.power

    def is_alive(self):
        """Return True if the character still has health left."""
        return self.health > 0

    def __str__(self):
        return f"{self.name} (HP: {self.health}, Power: {self.power})"


if __name__ == "__main__":
    hero = GameCharacter("Hero", health=120, power=15)
    goblin = GameCharacter("Goblin", health=60, power=8)

    print(hero)
    print(goblin)
    hero.attack(goblin)
    print(goblin)
    print("Goblin alive?", goblin.is_alive())