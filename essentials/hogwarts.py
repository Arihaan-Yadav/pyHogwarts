# Errors
class StudentInHouseError(Exception):
    pass

class TraitHouseError(Exception):
    pass


class Student:
    def __init__(self, name, trait):
        self.name = name
        self.trait = trait.lower()
        self.house = None

    def __str__(self):
        return f"A student of Hogwarts"


class House:
    def __init__(self, name: str, founder: str, animal: str, element: str):
        self.name = name
        self.founder = founder
        self.animal = animal
        self.element = element
        self.points = 0
        self.students: list[Student] = []

    def add_student(self, student: Student):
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
    def house_cup_winner(self):
        return max(self.houses.values(), key=lambda house: house.points)

    def __str__(self):
        return "Hogwarts School of Witchcraft and Wizardry"


class SortingHat:
    trait_map = {
        "brave": "Gryffindor",
        "studious": "Ravenclaw",
        "loyal": "Hufflepuff",
        "ambitious": "Slytherin"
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


def main(): # As a test!
    school = Hogwarts()

    student1 = Student("Harry Potter", "brave")
    student2 = Student("Draco Malfoy", "ambitious")

    sorter = SortingHat()
    sorter.sort_student(student1, school)

    school.houses["Gryffindor"].update_points(500)
    school.houses["Slytherin"].update_points(200)

    cup_winner = school.house_cup_winner()
    print(f"Winner: {cup_winner}")


if __name__ == "__main__":
    main()