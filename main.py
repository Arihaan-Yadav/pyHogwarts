import queue
import time
from essentials.hogwarts import (
    Hogwarts,
    SortingHat,
    Student,
    StudentInHouseError,
    TraitHouseError,
)


def process_sorting_queue(sorting_queue: queue.Queue[Student], school: Hogwarts) -> None:
    """Processes all students currently waiting in line for the Sorting Hat."""
    while not sorting_queue.empty():
        student = sorting_queue.get()
        print(f"\n🎩 Placing the Sorting Hat on {student.name}'s head...")
        time.sleep(1.5)  # Pause while the Sorting Hat thinks

        try:
            house_name = SortingHat.sort_student(student, school)
            print(f"✨ The Sorting Hat shouts: '{house_name.upper()}!'")
        except (TraitHouseError, StudentInHouseError) as e:
            print(f"⚠️ Sorting failed: {e}")
        finally:
            sorting_queue.task_done()


def add_new_student_to_queue(sorting_queue: queue.Queue[Student]) -> None:
    """Prompts for student details and adds them to the sorting queue."""
    name = input("\nEnter the student's name: ").strip()
    print("Available traits: brave, studious, loyal, ambitious")
    trait = input(f"Enter {name}'s dominant trait: ").strip()

    student = Student(name, trait)
    sorting_queue.put(student)
    print(f"📋 {name} has been added to the sorting line.")


def update_house_points(school: Hogwarts) -> None:
    """Prompts for a house and point adjustment."""
    house_name = input("\nWhich house? (Gryffindor/Ravenclaw/Hufflepuff/Slytherin): ").strip().title()
    if house_name not in school.houses:
        print(f"❌ '{house_name}' is not a valid Hogwarts house.")
        return

    try:
        points = int(input(f"How many points to add/deduct for {house_name}? (e.g., 50 or -10): "))
        school.houses[house_name].update_points(points)
        print(f"✅ {house_name} now has {school.houses[house_name].points} points.")
    except ValueError:
        print("❌ Please enter a valid integer for points.")


def view_standings(school: Hogwarts) -> None:
    """Displays all houses and their current points and rosters."""
    print("\n--- CURRENT HOUSE STANDINGS ---")
    for house in school.houses.values():
        roster = ", ".join(s.name for s in house.students) or "No students yet"
        print(f"• {house} | Students: {roster}")


def declare_house_cup(school: Hogwarts) -> None:
    """Dramatically pauses and announces the House Cup winner."""
    print("\n🏆 Dumbledore steps up to the podium in the Great Hall...")
    time.sleep(1.5)
    print("🥁 Tallying the final hourglasses...")
    time.sleep(2.0)

    winner = school.house_cup_winner()
    print(f"🎉 THE HOUSE CUP GOES TO {winner.name.upper()} WITH {winner.points} POINTS! 🎉\n")


def main():
    school = Hogwarts()
    sorting_queue: queue.Queue[Student] = queue.Queue()

    print(f"🏰 Welcome to {school}!")

    # Initial prompt: ask for the first student and sort them right away
    add_new_student_to_queue(sorting_queue)
    process_sorting_queue(sorting_queue, school)

    # Interactive main loop
    while True:
        print("\nWhat would you like to do next?")
        print("1. Add another student (and sort)")
        print("2. Add or deduct house points")
        print("3. View current house standings")
        print("4. Declare the House Cup winner")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_new_student_to_queue(sorting_queue)
            process_sorting_queue(sorting_queue, school)
        elif choice == "2":
            update_house_points(school)
        elif choice == "3":
            view_standings(school)
        elif choice == "4":
            declare_house_cup(school)
        elif choice == "5":
            print("👋 Mischief Managed. Goodbye and have a nice day!")
            break
        else:
            print("❌ Invalid choice. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()