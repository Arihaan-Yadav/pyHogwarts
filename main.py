import csv
import os
import queue
import time
from pathlib import Path
from essentials.hogwarts import (
    Hogwarts,
    SortingHat,
    Student,
    StudentInHouseError,
    TraitHouseError,
)

CSV_FILE = "hogwarts_students.csv"
CSV_HEADERS = ["name", "trait", "house"]


def load_students_from_csv(school: Hogwarts, filename: str = CSV_FILE) -> None:
    """Loads previously saved students from the CSV file into their houses."""
    if not os.path.exists(filename):
        return

    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        loaded_count = 0
        for row in reader:
            name = row["name"]
            trait = row["trait"]
            house_name = row["house"]

            if house_name in school.houses:
                student = Student(name, trait)
                school.houses[house_name].add_student(student)
                loaded_count += 1

    if loaded_count > 0:
        print(f"📂 Loaded {loaded_count} existing student(s) from '{filename}'.")


def save_student_to_csv(student: Student, filename: str = CSV_FILE) -> None:
    """Appends a newly sorted student to the CSV file."""
    file_exists = os.path.exists(filename)

    with open(filename, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_HEADERS)
        # Write the header row only if the file is brand new
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "name": student.name,
            "trait": student.trait,
            "house": student.house,
        })


def clear_csv_records(school: Hogwarts, filename: str = CSV_FILE) -> None:
    """Entirely removes the CSV file and resets all house rosters for the next term."""
    confirm = input(f"\n⚠️ Are you sure you want to delete '{filename}' and clear all rosters? (y/n): ").strip().lower()
    if confirm != "y":
        print("Deletion cancelled.")
        return

    # 1. Remove the CSV file from disk if it exists
    if os.path.exists(filename):
        os.remove(filename)
        print(f"🗑️ '{filename}' has been completely removed.")
    else:
        print(f"ℹ️ No '{filename}' file found on disk.")

    # 2. Clear active students in memory so the current session matches the clean slate
    for house in school.houses.values():
        house.students.clear()
        house.points = 0
    print("✨ All house rosters and points have been reset for the next term!")


def process_sorting_queue(sorting_queue: queue.Queue[Student], school: Hogwarts) -> None:
    """Processes students waiting in the queue and saves sorted students to CSV."""
    while not sorting_queue.empty():
        student = sorting_queue.get()
        print(f"\n🎩 Placing the Sorting Hat on {student.name}'s head...")
        time.sleep(1.5)

        try:
            house_name = SortingHat.sort_student(student, school)
            print(f"✨ The Sorting Hat shouts: '{house_name.upper()}!'")
            save_student_to_csv(student)
            print(f"💾 Saved {student.name} to '{CSV_FILE}'.")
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
    time.sleep(2)


def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    school = Hogwarts()
    sorting_queue: queue.Queue[Student] = queue.Queue()

    print(f"🏰 Welcome to {school}!")
    load_students_from_csv(school)

    # Ask if user wants to add a student immediately on startup
    start_add = input("\nWould you like to sort a new student right now? (y/n): ").strip().lower()
    if start_add == "y":
        add_new_student_to_queue(sorting_queue)
        process_sorting_queue(sorting_queue, school)

    while True:
        print("\nWhat would you like to do next?")
        print("1. Add another student (and sort)")
        print("2. Add or deduct house points")
        print("3. View current house standings")
        print("4. Declare the House Cup winner")
        print("5. Delete CSV & reset school for next term")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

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
            clear_csv_records(school)
        elif choice == "6":
            print("👋 Mischief Managed. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()
