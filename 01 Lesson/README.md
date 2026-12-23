# Lesson 01 — Python Automation Fundamentals 🐍

## 📌 Overview

This is the first practical project of my Automation Academy learning journey.

In this lesson, I explored the fundamentals of Python automation and built an **Automatic File Organizer** using Python's built-in libraries.

The project automatically identifies files based on their extensions and organizes them into appropriate folders.

## 🎯 Learning Objectives

- Understand the fundamentals of automation.
- Learn how automation workflows operate.
- Work with files and directories using Python.
- Understand file extensions and path handling.
- Automate repetitive file management tasks.
- Implement basic safety checks and preview mode.

## 🛠️ Technologies & Libraries

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| pathlib | File and directory handling |
| shutil | Moving files |
| VS Code | Development environment |

**Note:** All libraries used in this project are part of Python's standard library. No external packages are required.

## 📂 Project Structure

```text
lesson_01/
│
├── README.md
│
├── file_organizer.py
│
└── automation_lab/
    │
    ├── inbox/
    │
    └── organized/
        ├── Text/
        ├── Data/
        ├── Logs/
        ├── Documents/
        ├── Images/
        ├── Spreadsheets/
        ├── Videos/
        └── Archives/
```

## ⚙️ Project Functionality

The Automatic File Organizer performs the following operations:

1. Creates an inbox directory.
2. Generates sample files for testing.
3. Scans the inbox directory.
4. Identifies file extensions.
5. Categorizes files using a predefined mapping.
6. Creates destination folders.
7. Moves files into their respective folders.
8. Prevents overwriting existing files.

## 📁 Supported File Categories

| File Extension | Destination Folder |
|---|---|
| `.txt` | Text |
| `.csv` | Data |
| `.log` | Logs |
| `.pdf` | Documents |
| `.jpg` | Images |
| `.jpeg` | Images |
| `.png` | Images |
| `.xlsx` | Spreadsheets |
| `.mp4` | Videos |
| `.zip` | Archives |

## 🚀 How to Run the Project

### Prerequisites

- Python 3.x
- Visual Studio Code
- Basic knowledge of Python

### Step 1: Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### Step 2: Navigate to Lesson 01

```bash
cd Automation-Academy/lesson_01
```

### Step 3: Execute the Python Script

```bash
python file_organizer.py
```

### Step 4: Execute the File Organization

Initially, the project runs in preview mode.

```python
DRY_RUN = True
```

After reviewing the preview output, change it to:

```python
DRY_RUN = False
```

Run the script again to move the files.

## 🧠 Key Python Concepts Learned

| Concept | Description |
|---|---|
| `Path()` | Working with filesystem paths |
| `mkdir()` | Creating directories |
| `iterdir()` | Iterating through directory contents |
| `suffix` | Extracting file extensions |
| `get()` | Retrieving category mappings |
| `exists()` | Checking whether a path exists |
| `shutil.move()` | Moving files |
| Functions | Organizing reusable program logic |
| `if __name__ == "__main__"` | Python program entry point |

## 🔄 Automation Workflow

```text
Start
  |
  v
Create Inbox
  |
  v
Generate Sample Files
  |
  v
Scan Inbox Directory
  |
  v
Identify File Extension
  |
  v
Determine File Category
  |
  v
Create Destination Folder
  |
  v
Move File
  |
  v
Automation Completed
```

## 🛡️ Safety Features

- Preview mode using `DRY_RUN`.
- Existing files are not overwritten.
- Unsupported file extensions are skipped.
- The script operates inside its own project workspace.

**Important:** The generated sample files contain placeholder text. Files with extensions such as `.pdf`, `.jpg`, `.xlsx` and `.mp4` are not genuine files in those formats.

## 📈 What I Learned

Through this project, I learned how Python can automate repetitive tasks without requiring manual intervention.

I also understood the basic automation architecture:

**Trigger → Input → Logic → Action**

This is the foundation for more advanced automation systems involving APIs, browser automation, workflow tools and AI.
