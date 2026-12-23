
from pathlib import Path
import shutil

# 1. Define our automation workspace
BASE_DIR = Path(__file__).parent / "automation_lab"

INBOX = BASE_DIR / "inbox"
OUTPUT = BASE_DIR / "organized"

# 2. Safety setting
# True = only preview the operations
# False = actually move the files
DRY_RUN = True

# 3. Define file categories
CATEGORIES = {
    ".txt": "Text",
    ".csv": "Data",
    ".log": "Logs",
}

# 4. Create sample files for practice
def create_sample_files():

    INBOX.mkdir(parents=True, exist_ok=True)

    samples = {
        "notes.txt": "Meeting notes",
        "sales.csv": "product,amount\nPen,20\nBook,100",
        "app.log": "Application started",
    }

    for filename, content in samples.items():

        file_path = INBOX / filename

        if not file_path.exists():
            file_path.write_text(content, encoding="utf-8")


# 5. Main automation logic
def organize_files():

    for file_path in INBOX.iterdir():

        # Ignore folders
        if not file_path.is_file():
            continue

        # Identify the file category
        category = CATEGORIES.get(file_path.suffix.lower())

        if category is None:
            print(f"Skipped: {file_path.name}")
            continue

        # Create destination
        destination_folder = OUTPUT / category
        destination = destination_folder / file_path.name

        # Never overwrite an existing file
        if destination.exists():
            print(f"Already exists: {file_path.name}")
            continue

        if DRY_RUN:
            print(
                f"Would move: {file_path.name} "
                f"-> {category}"
            )

        else:
            destination_folder.mkdir(
                parents=True,
                exist_ok=True
            )

            shutil.move(str(file_path), str(destination))

            print(f"Moved: {file_path.name} -> {category}")


# 6. Run the automation
if __name__ == "__main__":

    print("Starting automation...")

    create_sample_files()
    organize_files()

    print("Automation completed!")
