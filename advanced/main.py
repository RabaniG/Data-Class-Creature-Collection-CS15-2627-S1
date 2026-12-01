# Data class creature advanced section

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

print("\nCreate your own creature")
while True:
    user_name = input("Enter the creature's name: ").strip()
    if user_name != "":
        break
    print("The creature's name cannot be empty.")

while True:
    user_species = input("Enter the creature's species: ").strip()
    if user_species != "":
        break
    print("The creature's species cannot be empty.")

while True:
    try:
        user_level = int(input("Enter the creature's level: "))
        if user_level >= 0:
            break
        print("Enter a whole number 0 or greater for the level.")
    except ValueError:
        print("Enter a valid integer for the level.")

while True:
    try:
        user_health = float(input("Enter the creature's health: "))
        break
    except ValueError:
        print("Enter a number for the health.")

user_creature = Creature(user_name, user_species, user_level, user_health)

print("\nYour creature:")
print("Name:", user_creature.name)
print("Species:", user_creature.species)
print("Level:", user_creature.level)
print("Health:", user_creature.health)