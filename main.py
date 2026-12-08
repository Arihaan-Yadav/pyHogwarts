import csv
import os
import queue
import random
import time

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
    if not os.path.exists(filename):
        return
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        loaded_count = 0
        for row in reader:
            if row["house"] in school.houses:
                student = Student(row["name"], row["trait"])
                school.houses[row["house"]].add_student(student)
                loaded_count += 1
    if loaded_count > 0:
        print(f"📂 Loaded {loaded_count} existing student(s) from '{filename}'.")


def read_csv_records(filename: str = CSV_FILE) -> None:
    if not os.path.exists(filename):
        print(f"\nℹ️ No '{filename}' file found yet. Sort a student first!")
        return
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        print(f"\nℹ️ '{filename}' is currently empty.")
        return
    print(f"\n📄 --- RECORDS IN '{filename}' ({len(rows)} total) ---")
    print(f"{'No.':<5} {'Name':<22} {'Trait':<12} {'House':<15}")
    print("-" * 56)
    for idx, row in enumerate(rows, start=1):
        print(f"{idx:<5} {row['name']:<22} {row['trait']:<12} {row['house']:<15}")


def save_student_to_csv(student: Student, filename: str = CSV_FILE) -> None:
    file_exists = os.path.exists(filename)
    with open(filename, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_HEADERS)
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "name": student.name,
            "trait": student.trait,
            "house": student.house,
        })


def clear_csv_records(school: Hogwarts, filename: str = CSV_FILE) -> None:
    first_confirm = input(
        f"\n⚠️ Are you sure you want to delete '{filename}' and reset all rosters? (y/n): "
    ).strip().lower()
    if first_confirm != "y":
        print("Deletion cancelled.")
        return

    second_confirm = input(
        "🚨 FINAL WARNING: Type 'DELETE' to permanently erase all records: "
    ).strip()
    if second_confirm != "DELETE":
        print("Second confirmation failed. Deletion cancelled.")
        return

    if os.path.exists(filename):
        os.remove(filename)
        print(f"🗑️ '{filename}' has been completely removed.")
    else:
        print(f"ℹ️ No '{filename}' file found on disk.")

    for house in school.houses.values():
        house.students.clear()
        house.points = 0
    print("✨ All house rosters and points have been reset for the next term!")


def take_sorting_quiz() -> str:
    scores = {"brave": 0, "studious": 0, "loyal": 0, "ambitious": 0}
    print("\n🎩 The Sorting Hat speaks inside your mind...")
    time.sleep(1.0)
    print("\nQuestion 1: A troll breaks into the dungeons! What do you do?")
    print("  1. Draw your wand and charge in to protect others")
    print("  2. Recall its weaknesses from your textbooks")
    print("  3. Stay with your friends and evacuate younger students")
    print("  4. Slip past in the chaos to claim the glory")
    q1 = input("Your choice (1-4): ").strip()
    if q1 == "1":
        scores["brave"] += 2
    elif q1 == "2":
        scores["studious"] += 2
    elif q1 == "3":
        scores["loyal"] += 2
    elif q1 == "4":
        scores["ambitious"] += 2

    print("\nQuestion 2: Which magical artifact calls to you most?")
    print("  1. A gleaming sword forged for a hero")
    print("  2. A diadem said to grant boundless wisdom")
    print("  3. A golden cup that brings warmth and unity")
    print("  4. An ancient locket radiating hidden power")
    q2 = input("Your choice (1-4): ").strip()
    if q2 == "1":
        scores["brave"] += 2
    elif q2 == "2":
        scores["studious"] += 2
    elif q2 == "3":
        scores["loyal"] += 2
    elif q2 == "4":
        scores["ambitious"] += 2

    return max(scores, key=lambda k: scores[k])


def process_sorting_queue(sorting_queue: queue.Queue[Student], school: Hogwarts) -> None:
    while not sorting_queue.empty():
        current = sorting_queue.get()
        print(f"\n🎩 Placing the Sorting Hat on {current.name}'s head...")
        time.sleep(1.5)
        try:
            house_name = SortingHat.sort_student(current, school)
            print(f"✨ The Sorting Hat shouts: '{house_name.upper()}!'")
            save_student_to_csv(current)
            print(f"💾 Saved {current.name} to '{CSV_FILE}'.")
        except (TraitHouseError, StudentInHouseError) as e:
            print(f"⚠️ Sorting failed: {e}")
        finally:
            sorting_queue.task_done()

def create_and_sort_student(
    sorting_queue: queue.Queue[Student],
    school: Hogwarts,
    allow_quiz: bool = True,
) -> Student:
    name = input("\n🧙 Enter the student's name: ").strip() or "New Student"
    mode = input("Take the Sorting Hat Quiz (1) or enter a trait directly (2)? ").strip() if allow_quiz else "2"

    if mode == "1":
        trait = take_sorting_quiz()
    else:
        print("Available traits: brave, studious, loyal, ambitious")
        trait = input(f"Enter {name}'s dominant trait: ").strip().lower()
        if trait not in SortingHat.trait_map:
            print("⚠️ Unknown trait—the Sorting Hat senses bravery in you!")
            trait = "brave"

    student = Student(name, trait)
    sorting_queue.put(student)
    print(f"📋 {student.name} has been added to the sorting line.")
    process_sorting_queue(sorting_queue, school)
    return student


def attend_charms_class(player: Student, school: Hogwarts) -> None:  # pyright: ignore[reportUnreachable, reportUnreachable]
    print("\n✨ --- CHARMS CLASS WITH PROFESSOR FLITWICK --- ✨")
    lessons = [
        ("Expelliarmus", 26, 15, 6.0),
        ("Stupefy", 34, 20, 5.5),
        ("Incendio", 42, 25, 5.0),
    ]
    next_lesson = next((lesson for lesson in lessons if lesson[0] not in player.spells), None)
    if next_lesson is None:
        print("🎓 Professor Flitwick: 'You mastered every charm! +15 House Points!'")
        school.houses[player.house].update_points(15)
        return

    spell_name, power, cost, time_limit = next_lesson
    print(f"Today's spell: {spell_name} (Power: {power}, Energy Cost: {cost})")
    print(f"Type '{spell_name}' accurately in under {time_limit:.1f} seconds!")
    input("Press Enter when your wand is ready...")

    start_time = time.time()
    typed = input("Cast now! > ").strip()
    elapsed = time.time() - start_time

    if typed.lower() == spell_name.lower() and elapsed <= time_limit:
        player.learn_spell(spell_name, power, cost)
        school.houses[player.house].update_points(25)
        print(f"🌟 Cast in {elapsed:.2f}s! Learned {spell_name} (+25 points for {player.house})!")
    elif typed.lower() != spell_name.lower():
        print(f"💥 Sparks fizzle! You typed '{typed}' instead of '{spell_name}'.")
    else:
        print(f"⏱️ Too slow ({elapsed:.2f}s)! Try again next class.")


def attend_potions_class(player: Student, school: Hogwarts) -> None:
    print("\n🧪 --- POTIONS CLASS WITH PROFESSOR SNAPE --- 🧪")
    riddles = [
        ("What stone from a goat's stomach saves you from most poisons?", "bezoar"),
        ("Which golden potion grants the drinker liquid luck?", "felix felicis"),
        ("What plant lets a wizard breathe underwater for an hour?", "gillyweed"),
    ]
    question, answer = random.choice(riddles)
    print(f"Snape glares at you: '{question}'")
    guess = input("Your answer: ").strip().lower()

    if answer in guess:
        player.potions += 1
        school.houses[player.house].update_points(20)
        print(f"🧪 Brewed a Wiggenweld Potion (+50 HP) and earned +20 points for {player.house}!")
    else:
        school.houses[player.house].update_points(-10)
        print(f"💨 Cauldron melted! The answer was '{answer}'. -10 points from {player.house}.")


def duel_rival(player: Student, school: Hogwarts) -> None:
    rivals = [
        ("Draco Malfoy", "ambitious", "Slytherin"),
        ("Cedric Diggory", "loyal", "Hufflepuff"),
        ("Luna Lovegood", "studious", "Ravenclaw"),
        ("Harry Potter", "brave", "Gryffindor"),
    ]
    available_rivals = [r for r in rivals if r[2] != player.house]
    r_name, r_trait, r_house = random.choice(available_rivals)

    rival = Student(r_name, r_trait)
    rival.house = r_house
    rival.learn_spell("Expelliarmus", 24, 15)

    print(f"\n⚔️ --- WIZARD DUEL: {player.name} vs {rival.name} ({rival.house}) --- ⚔️")
    time.sleep(1.0)

    while player.is_conscious() and rival.is_conscious():
        print(f"\n[{player.name}: {player.hp}/{player.max_hp} HP | {player.energy}/{player.max_energy} Energy | Potions: {player.potions}]")
        print(f"[{rival.name}: {rival.hp}/{rival.max_hp} HP]")

        spell_list = list(player.spells.keys())
        for idx, s_name in enumerate(spell_list, start=1):
            info = player.spells[s_name]
            effect = f"Heal {abs(info['power'])}" if info["power"] < 0 else f"Dmg ~{info['power']}"
            print(f"  {idx}. Cast {s_name} ({effect}, Cost: {info['cost']} Energy)")
        print(f"  {len(spell_list) + 1}. Drink Wiggenweld Potion (+50 HP)")
        print(f"  {len(spell_list) + 2}. Focus & Recover (+20 Energy)")

        choice = input("Choose your action: ").strip()

        if choice.isdigit() and 1 <= int(choice) <= len(spell_list):
            chosen_spell = spell_list[int(choice) - 1]
            print(player.cast_spell(chosen_spell, rival))
        elif choice == str(len(spell_list) + 1):
            if player.potions > 0:
                player.potions -= 1
                player.hp = min(player.max_hp, player.hp + 50)
                print(f"🧪 HP restored to {player.hp}/{player.max_hp}!")
            else:
                print("❌ No potions left! Lost your turn.")
        elif choice == str(len(spell_list) + 2):
            player.energy = min(player.max_energy, player.energy + 20)
            print(f"🧘 Recovered 20 Energy ({player.energy}/{player.max_energy}).")
        else:
            print("❌ You hesitated and lost your turn!")

        if not rival.is_conscious():
            break

        time.sleep(1.0)
        if rival.energy < 10:
            rival.energy = min(rival.max_energy, rival.energy + 20)
            print(f"🧘 {rival.name} recovers energy!")
        else:
            usable = [s for s, d in rival.spells.items() if rival.energy >= d["cost"]]
            print(rival.cast_spell(random.choice(usable), player))

    if player.is_conscious():
        print(f"\n🏆 VICTORY! Defeated {rival.name} (+50 House Points for {player.house})!")
        school.houses[player.house].update_points(50)
    else:
        print(f"\n💫 Stunned by {rival.name}! (-15 House Points).")
        school.houses[player.house].update_points(-15)

    player.rest()


def simulate_rival_houses(school: Hogwarts, player_house: str) -> None:
    for house_name, house in school.houses.items():
        if house_name != player_house:
            house.update_points(random.randint(10, 30))


def view_standings(school: Hogwarts) -> None:
    print("\n--- CURRENT HOUSE CUP STANDINGS ---")
    ranked = sorted(school.houses.values(), key=lambda h: h.points, reverse=True)
    for rank, house in enumerate(ranked, start=1):
        roster = ", ".join(s.name for s in house.students) or "No students yet"
        print(f"{rank}. {house.name}: {house.points} pts | Students: {roster}")


def declare_house_cup(school: Hogwarts) -> None:
    print("\n🏆 Dumbledore steps up to the podium in the Great Hall...")
    time.sleep(1.5)
    print("🥁 Tallying the final hourglasses...")
    time.sleep(2.0)
    winner = school.house_cup_winner()
    print(f"🎉 THE HOUSE CUP GOES TO {winner.name.upper()} WITH {winner.points} POINTS! 🎉\n")
    time.sleep(2.0)


def run_game_loop(player: Student, school: Hogwarts, sorting_queue: queue.Queue[Student]) -> None:
    day = 1
    max_days = 7

    while True:
        print("\n==========================================")
        print(f"📅 DAY {day}/{max_days} | {player} | Potions: {player.potions}")
        print("==========================================")
        print("1. Attend Charms Class (Learn Spells & Earn Points)")
        print("2. Attend Potions Class (Brew Healing Potions)")
        print("3. Enter the Dueling Club (Battle a Rival)")
        print("4. Sort another new student into Hogwarts")
        print("5. View House Cup standings")
        print("6. Read saved CSV records")
        print("7. Declare House Cup Winner Early")
        print("8. Delete CSV & reset school (Double Confirmation)")
        print("9. Exit Game")

        choice = input("Choose an action (1-9): ").strip()

        if choice == "1":
            attend_charms_class(player, school)
            simulate_rival_houses(school, player.house)
            day += 1
        elif choice == "2":
            attend_potions_class(player, school)
            simulate_rival_houses(school, player.house)
            day += 1
        elif choice == "3":
            duel_rival(player, school)
            simulate_rival_houses(school, player.house)
            day += 1
        elif choice == "4":
            create_and_sort_student(sorting_queue, school, allow_quiz=False)
        elif choice == "5":
            view_standings(school)
        elif choice == "6":
            read_csv_records()
        elif choice == "7":
            declare_house_cup(school)
        elif choice == "8":
            clear_csv_records(school)
        elif choice == "9":
            print("👋 Mischief Managed. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select a number from 1 to 9.")

        if day > max_days:
            print("\n🔔 The school year has ended! Everyone gathers in the Great Hall...")
            declare_house_cup(school)
            if input("Play another 7-day term? (y/n): ").strip().lower() == "y":
                day = 1
                player.rest()
            else:
                print("👋 Thanks for playing pyHogwarts!")
                break


def main() -> None:
    os.system("cls" if os.name == "nt" else "clear")
    school = Hogwarts()
    sorting_queue: queue.Queue[Student] = queue.Queue()

    print(f"🏰 Welcome to {school} — Student RPG Edition!")
    load_students_from_csv(school)

    player = create_and_sort_student(sorting_queue, school, allow_quiz=True)
    run_game_loop(player, school, sorting_queue)


if __name__ == "__main__":
    main()
