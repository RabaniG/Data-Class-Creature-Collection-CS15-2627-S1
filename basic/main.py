# Data class creature basic section

from dataclasses import dataclass


@dataclass
class Creature:
    name: str
    species: str
    level: int
    health: float


creature1 = Creature("Ember", "Dragon", 8, 92.5)
creature2 = Creature("Moss", "Golem", 5, 120.0)
creature3 = Creature("Ripple", "Water Sprite", 3, 64.5)

print("Creature 1:")
print("Name:", creature1.name)
print("Species:", creature1.species)
print("Level:", creature1.level)
print("Health:", creature1.health)

print("\nCreature 2:")
print("Name:", creature2.name)
print("Species:", creature2.species)
print("Level:", creature2.level)
print("Health:", creature2.health)

print("\nCreature 3:")
print("Name:", creature3.name)
print("Species:", creature3.species)
print("Level:", creature3.level)
print("Health:", creature3.health)

creature1.level = 9
creature1.health = 100.0

print("\nCreature 1's level and health have been updated.")
print("\nUpdated Creature 1:")
print("Name:", creature1.name)
print("Species:", creature1.species)
print("Level:", creature1.level)
print("Health:", creature1.health)

print("\nCreature 2 is unchanged:")
print("Name:", creature2.name)
print("Species:", creature2.species)
print("Level:", creature2.level)
print("Health:", creature2.health)

print("\nCreature 3 is unchanged:")
print("Name:", creature3.name)
print("Species:", creature3.species)
print("Level:", creature3.level)
print("Health:", creature3.health)