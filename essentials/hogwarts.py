import random


# Errors
class StudentInHouseError(Exception):
    pass


class TraitHouseError(Exception):
    pass


class Student:
    def __init__(self, name: str, trait: str):
        self.name = name
        self.trait = trait.lower()
        self.house: str | None = None

        # RPG Stats
        self.hp: int = 100
        self.max_hp: int = 100
        self.energy: int = 60
        self.max_energy: int = 60
        self.potions: int = 1
        self.spells: dict[str, dict[str, int]] = {
            "Flipendo": {"power": 18, "cost": 10},   # Basic knockback jinx
            "Protego": {"power": -20, "cost": 15},   # Healing / shield charm
        }

    def is_conscious(self) -> bool:
        return self.hp > 0

    def learn_spell(self, spell_name: str, power: int, cost: int) -> None:
        self.spells[spell_name] = {"power": power, "cost": cost}

    def rest(self) -> None:
        self.hp = self.max_hp
        self.energy = self.max_energy

    def cast_spell(self, spell_name: str, target: "Student") -> str:
        if spell_name not in self.spells:
            return f"❌ {self.name} doesn't know {spell_name}!"

        spell = self.spells[spell_name]
        if self.energy < spell["cost"]:
            return f"⚠️ {self.name} doesn't have enough energy for {spell_name}!"

        self.energy -= spell["cost"]
        power = spell["power"]

        if power < 0:
            heal_amount = abs(power)
            self.hp = min(self.max_hp, self.hp + heal_amount)
            return f"🛡️ {self.name} casts {spell_name} and restores {heal_amount} HP! (HP: {self.hp}/{self.max_hp})"
        else:
            variance = random.randint(-3, 4)
            damage = max(5, power + variance)
            target.hp = max(0, target.hp - damage)
            return f"⚡ {self.name} casts {spell_name} at {target.name} for {damage} damage! ({target.name} HP: {target.hp}/{target.max_hp})"

    def __str__(self) -> str:
        return f"{self.name} ({self.house or 'Unsorted'}) | HP: {self.hp}/{self.max_hp}"


class House:
    def __init__(self, name: str, founder: str, animal: str, element: str):
        self.name = name
        self.founder = founder
        self.animal = animal
        self.element = element
        self.points = 0
        self.students: list[Student] = []

    def add_student(self, student: Student) -> None:
        self.students.append(student)
        student.house = self.name

    def update_points(self, amount: int) -> None:
        self.points = max(0, self.points + amount)

    def __str__(self) -> str:
        return f"{self.name} ({self.points} points, {len(self.students)} students, and {self.founder} as founder of {self.name})"


class Hogwarts:
    def __init__(self):
        self.houses: dict[str, House] = {
            "Gryffindor": House("Gryffindor", "Godric Gryffindor", "Lion", "Fire"),
            "Ravenclaw": House("Ravenclaw", "Rowena Ravenclaw", "Eagle", "Air"),
            "Hufflepuff": House("Hufflepuff", "Helga Hufflepuff", "Badger", "Earth"),
            "Slytherin": House("Slytherin", "Salazar Slytherin", "Serpent", "Water"),
        }

    def house_cup_winner(self) -> House:
        return max(self.houses.values(), key=lambda house: house.points)

    def __str__(self) -> str:
        return "Hogwarts School of Witchcraft and Wizardry"


class SortingHat:
    trait_map = {
        "brave": "Gryffindor",
        "studious": "Ravenclaw",
        "loyal": "Hufflepuff",
        "ambitious": "Slytherin",
    }

    @classmethod
    def sort_student(cls, student: Student, hogwarts: Hogwarts) -> str:
        if student.house is not None:
            raise StudentInHouseError(f"{student.name} is already sorted into {student.house}!")

        house_name = cls.trait_map.get(student.trait)
        if house_name is None:
            raise TraitHouseError(f"No house configured for trait: {student.trait!r}")

        hogwarts.houses[house_name].add_student(student)
        return house_name
