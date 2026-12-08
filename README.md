# 🏰 pyHogwarts: A Hogwarts School Management & Sorting Simulation

A Python command-line application built with Object-Oriented Programming (OOP) that simulates the Hogwarts Sorting Ceremony, manages House Cup points, queues incoming students, and persists student rosters using CSV files.

---

## ✨ Features

- **🎩 The Sorting Hat (`SortingHat`):** Automatically assigns students to **Gryffindor**, **Ravenclaw**, **Hufflepuff**, or **Slytherin** based on their dominant personality trait (`brave`, `studious`, `loyal`, `ambitious`).
- **📋 FIFO Sorting Queue (`queue.Queue`):** Lines up incoming students in order and simulates Sorting Hat deliberation with dramatic `time.sleep()` pauses.
- **🏆 House Cup Tracking:** Add or deduct points for any house, view live house rosters and standings, and declare the House Cup winner.
- **💾 Automatic CSV Persistence & Reader:** Automatically creates and updates `hogwarts_students.csv` whenever a student is sorted, reloads existing rosters on startup, and lets you read all saved CSV records directly from the menu.
- **🗑️ Safe Term Reset:** Includes a two-step confirmation system (`y/n` + typing `DELETE`) to wipe `hogwarts_students.csv` and reset house rosters for a new term.
- **🛡️ Custom Exception Handling:** Uses dedicated `StudentInHouseError` and `TraitHouseError` exceptions to guard against duplicate sorting or invalid traits.
- **📦 Standalone Executable Builder:** Includes `build.bat` and `build.sh` scripts to compile `pyHogwarts` into a standalone app with a custom `.ico` icon.

---

## 📁 Project Structure

```text
hogwarts-project/
├── main.py                  # Interactive CLI, queue processing, and CSV file management
├── app_icon.ico             # Custom application icon for the compiled executable
├── build.bat                # Automated setup & PyInstaller build script (Windows)
├── build.sh                 # Automated setup & PyInstaller build script (macOS/Linux)
├── hogwarts_students.csv    # Auto-generated on first student sort (stores name, trait, house)
├── README.md                # Project documentation
├── .gitignore               # Git ignore rules for cache, build outputs, and local CSV saves
└── essentials/
    └── hogwarts.py          # Core OOP models (Hogwarts, House, Student, SortingHat, Exceptions)
```

---

## 💻 Installing Python (All Operating Systems)

This project requires **Python 3.10 or higher** (for modern union type annotations like `str | None`). Running `main.py` directly requires no third-party packages (`csv`, `time`, `queue`, and `os` are built into Python).

### 🪟 Windows

1. **Official Installer (Recommended):**
   - Download the latest Windows installer from [python.org/downloads](https://python.org).
   - Run the `.exe` installer and **check the box `"Add python.exe to PATH"`** at the bottom before clicking **Install Now**.
2. **Via Winget (Windows Package Manager):**
   ```powershell
   winget install -e --id Python.Python.3.12
   ```
3. **Via Microsoft Store:**
   - Open the **Microsoft Store** app, search for **Python 3.12** (or newer), and click **Get**.
4. **Via Scoop or Chocolatey:**
   ```powershell
   # Scoop
   scoop install python

   # Chocolatey (Run PowerShell as Administrator)
   choco install python
   ```

---

### 🍎 macOS

1. **Official Installer:**
   - Download the universal macOS `.pkg` installer from [python.org/downloads/macos](https://python.org) and follow the setup wizard.
2. **Via Homebrew (Recommended for Developers):**
   ```bash
   brew install python
   ```
3. **Via pyenv (Manage Multiple Python Versions):**
   ```bash
   brew install pyenv
   pyenv install 3.12.7
   pyenv global 3.12.7
   ```
4. **Via Xcode Command Line Tools (Installs Apple's bundled Python 3):**
   ```bash
   xcode-select --install
   ```

---

### 🐧 Linux

1. **Debian / Ubuntu / Linux Mint (`apt`):**
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip
   ```
   *(To install a newer version on older Ubuntu releases, use the `deadsnakes` PPA: `sudo add-apt-repository ppa:deadsnakes/ppa && sudo apt install python3.12`)*
2. **Fedora / RHEL / CentOS (`dnf`):**
   ```bash
   sudo dnf install python3
   ```
3. **Arch Linux / Manjaro (`pacman`):**
   ```bash
   sudo pacman -S python
   ```
4. **openSUSE (`zypper`):**
   ```bash
   sudo zypper install python3
   ```
5. **Cross-Distro via uv:**
   ```bash
   curl -LsSf https://astral.sh | sh
   uv python install 3.12
   ```

### ✅ Verify Your Installation

Open your terminal or command prompt and run:
```bash
python --version
# or on macOS/Linux:
python3 --version
```
Make sure the output shows `Python 3.10.x` or newer.

---

## 🚀 Running the Application

### Option A: Run Directly with Python
1. Clone or download the project directory.
2. Navigate into the root project folder (`hogwarts-project/`) where `main.py` and the `essentials/` folder are located:
   ```bash
   cd path/to/hogwarts-project
   ```
3. Launch the application:
   ```bash
   # Windows
   python main.py

   # macOS / Linux
   python3 main.py
   ```

---

### Option B: Build a Standalone Executable (`.exe`) with Custom Icon
Because compiled binaries (`dist/`, `build/`, `*.exe`) are excluded from Git via `.gitignore`, you can build your own standalone executable locally in one step:

#### 🪟 Windows (`build.bat`)
Double-click **`build.bat`** in the root folder—or run it from Command Prompt:
```bat
build.bat
```
This automatically checks for Python (installing it via `winget` if missing), installs `pyinstaller`, and compiles **`dist\pyHogwarts.exe`** with your custom icon.

#### 🍎 macOS / 🐧 Linux (`build.sh`)
Open your terminal in the root folder, make the script executable, and run it:
```bash
chmod +x build.sh
./build.sh
```
This installs `pyinstaller` and outputs your standalone executable inside the **`dist/`** folder.

---

## 🎮 Usage Guide

### 1. Startup & Automatic Roster Loading
When `main.py` (or `pyHogwarts.exe`) starts, it checks for `hogwarts_students.csv` in the current directory:
- **First Run:** No CSV exists yet. The program greets you and asks if you want to sort a new student immediately (`y/n`).
- **Subsequent Runs:** Existing students are automatically loaded into their houses (`📂 Loaded X existing student(s) from 'hogwarts_students.csv'`).

### 2. Main Menu Walkthrough

| Option | Action | Detailed Behavior |
| :--- | :--- | :--- |
| **1** | **Add another student (and sort)** | Prompts for a student's **name** and **trait**, places them in a FIFO `queue.Queue`, pauses `1.5s` while the Sorting Hat deliberates, assigns their house, and appends them to `hogwarts_students.csv`. |
| **2** | **Add or deduct house points** | Prompts for a house name (`Gryffindor`, `Ravenclaw`, `Hufflepuff`, or `Slytherin`) and an integer (e.g., `50` to award points or `-20` to deduct). House points automatically floor at `0` and cannot become negative. |
| **3** | **View current house standings** | Prints every house's founder, current point total, student count, and full list of sorted student names in memory. |
| **4** | **Read & display saved CSV records** | Reads `hogwarts_students.csv` directly from disk using `csv.DictReader` and displays a formatted table of all saved rows (`No.`, `Name`, `Trait`, `House`). |
| **5** | **Declare the House Cup winner** | Runs a `3.5s` dramatic countdown and crowns the house with the highest point total (`max()`). |
| **6** | **Delete CSV & reset school for next term** | Triggers a two-stage safety check before permanently deleting `hogwarts_students.csv` from disk and resetting all in-memory rosters and points to `0`. |
| **7** | **Exit** | Exits the program cleanly. All previously sorted students remain safely stored in `hogwarts_students.csv`. |

### 3. Supported Traits & House Mapping

Traits are **case-insensitive** (e.g., `Brave`, `BRAVE`, and `brave` all work). Entering an unrecognized trait raises `TraitHouseError` and safely returns you to the menu without crashing.

| Trait | Assigned House | Founder | Mascot | Element |
| :--- | :--- | :--- | :--- | :--- |
| `brave` | **Gryffindor** | Godric Gryffindor | Lion | Fire |
| `studious` | **Ravenclaw** | Rowena Ravenclaw | Eagle | Air |
| `loyal` | **Hufflepuff** | Helga Hufflepuff | Badger | Earth |
| `ambitious` | **Slytherin** | Salazar Slytherin | Serpent | Water |

### 4. Example Terminal Session

```text
🏰 Welcome to Hogwarts School of Witchcraft and Wizardry!

Would you like to sort a new student right now? (y/n): y

Enter the student's name: Hermione Granger
Available traits: brave, studious, loyal, ambitious
Enter Hermione Granger's dominant trait: studious
📋 Hermione Granger has been added to the sorting line.

🎩 Placing the Sorting Hat on Hermione Granger's head...
✨ The Sorting Hat shouts: 'RAVENCLAW!'
💾 Saved Hermione Granger to 'hogwarts_students.csv'.

What would you like to do next?
1. Add another student (and sort)
2. Add or deduct house points
3. View current house standings
4. Read & display saved CSV records
5. Declare the House Cup winner
6. Delete CSV & reset school for next term
7. Exit
Choose an option (1-7): 4

📄 --- RECORDS IN 'hogwarts_students.csv' (1 total) ---
No.   Name                   Trait        House          
--------------------------------------------------------
1     Hermione Granger       studious     Ravenclaw      
```

### 5. Resetting for a New Term (Option 6)
To prevent accidental data loss, Option `6` requires two distinct confirmations:
1. Type `y` at the first `(y/n)` prompt.
2. Type `DELETE` in **all caps** at the final warning prompt.

Once confirmed, `hogwarts_students.csv` is removed from disk. The next time you sort a student, a brand-new CSV file is generated automatically.

---

## 🛠️ Troubleshooting

- **`ModuleNotFoundError: No module named 'essentials'`:** Make sure you run `python main.py` (or `build.bat` / `build.sh`) from inside the root `hogwarts-project/` directory, not from inside `essentials/`.
- **`TypeError: unsupported operand type(s) for |`:** Your Python version is older than 3.10. Upgrade to Python 3.10+ using the installation guide above.
- **CSV file not found:** `hogwarts_students.csv` is only created after the **first student** is successfully sorted.
- **Windows SmartScreen warning on `pyHogwarts.exe`:** Because locally compiled executables are unsigned, Windows Defender may show *"Windows protected your PC"*. Click **More info** → **Run anyway**.

---

## 🪄 License

This project is open-source and free to use for learning and personal projects. *Mischief Managed!*
