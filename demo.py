"""Demo script showing GameCharacter in action."""

from game_character import GameCharacter

knight = GameCharacter("Knight", health=100, power=20)
dragon = GameCharacter("Dragon", health=200, power=30)

knight.attack(dragon)
dragon.attack(knight)
knight.heal(15)

print(knight)
print(dragon)