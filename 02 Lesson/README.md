# Lesson 02 — Task Scheduling & Event-Driven Automation ⏰

## 📌 Overview

In this lesson, I explored how Python programs can execute automatically at predefined times or in response to specific events.

I learned the fundamentals of task scheduling, Python-based scheduling, operating system schedulers, and event-driven automation.

As a practical project, I developed an **Automated Daily Report Generator** that scans an input directory, collects file information, and generates a report automatically.

## 🎯 Learning Objectives

- Understand task scheduling and its applications.
- Learn the difference between time-based and event-driven automation.
- Schedule Python functions using the `schedule` library.
- Understand Windows Task Scheduler.
- Explore Cron Jobs and operating system scheduling.
- Generate automated reports using Python.
- Implement logging and basic error handling.
- Understand the fundamentals of event-driven workflows.

## 🛠️ Technologies & Libraries

| Technology / Library | Purpose |
|---|---|
| Python 3 | Core programming language |
| datetime | Date and time operations |
| pathlib | File and directory handling |
| logging | Automation activity tracking |
| schedule | Python-based task scheduling |
| Windows Task Scheduler | Operating system-level scheduling |

## 📂 Project Structure

```text
lesson_02/
│
├── README.md
│
├── scheduled_report.py
│
├── input_files/
│
├── reports/
│
└── logs/
    └── automation.log
```

## ⚙️ Project 01 — Automated Daily Report Generator

### Project Description

The Automated Daily Report Generator is a Python-based automation project that collects information from an input directory and generates a text report.

The program records:

- Current date and time.
- Total number of files received.
- Names of available files.
- Report generation status.

### Key Features

1. Automatically creates required directories.
2. Scans the input directory.
3. Collects available file names.
4. Calculates the total number of files.
5. Generates a timestamped daily report.
6. Saves reports in the reports directory.
7. Records execution details using Python logging.
8. Handles exceptions and logs failures.

## 🔄 Automation Workflow

```text
Scheduled Trigger
       |
       v
Python Script Starts
       |
       v
Check Input Directory
       |
       v
Collect File Information
       |
       v
Process File Data
       |
       v
Generate Daily Report
       |
       v
Save Report
       |
       v
Record Execution Logs
       |
       v
Automation Completed
```

## 🚀 How to Run the Project

### Prerequisites

- Python 3.x
- Visual Studio Code
- Basic Python knowledge

### Step 1: Navigate to Lesson 02

```bash
cd Automation-Academy/lesson_02
```

### Step 2: Run the Python Script

```bash
python scheduled_report.py
```

### Step 3: Add Sample Files

Place some sample files inside the `input_files` directory.

Example:

```text
input_files/
│
├── customer_data.csv
├── invoice.pdf
└── sales.xlsx
```

### Step 4: Check Generated Reports

After executing the script, check the `reports` directory.

Example report:

```text
AUTOMATED DAILY REPORT
===================================
Date: 2026-12-24
Time: 09:00:00
Total files received: 3

FILE DETAILS
-----------------------------------
1. customer_data.csv
2. invoice.pdf
3. sales.xlsx

Report generated successfully.
```

The actual date, time, and filenames will depend on execution.

## ⏰ Task Scheduling

### 1. Python-Based Scheduling

The Python `schedule` library allows functions to execute at predefined intervals.

Installation:

```bash
pip install schedule
```

Example:

```python
import schedule
import time

def my_task():
    print("Automation executed!")

schedule.every(10).seconds.do(my_task)

while True:
    schedule.run_pending()
    time.sleep(1)
```

### 2. Windows Task Scheduler

Windows Task Scheduler allows Python scripts to execute automatically based on configured schedules.

The configuration involves:

1. Creating a basic task.
2. Defining the task name and description.
3. Selecting a daily trigger.
4. Configuring the execution time.
5. Selecting the Python interpreter.
6. Providing the Python script path.
7. Testing the task manually.

### 3. Cron Jobs

Cron is a time-based job scheduler commonly used in Linux and Unix-like operating systems.

Example:

```cron
0 9 * * * python3 /path/to/scheduled_report.py
```

This schedules the Python script to run daily at 9:00 AM according to the machine's configured timezone.

## ⚡ Event-Driven Automation

Event-driven automation executes an action when a particular event occurs instead of waiting for a predefined schedule.

### Examples

| Event | Automated Action |
|---|---|
| New file arrives | Organize the file |
| Contact form submitted | Send confirmation email |
| New customer registered | Save customer information |
| New email received | Process email content |
| API webhook received | Trigger a Python workflow |

### Important Technologies

| Technology | Purpose |
|---|---|
| Webhooks | Receive event notifications |
| FastAPI | Handle incoming HTTP requests |
| Watchdog | Monitor filesystem events |
| Redis | Messaging and data infrastructure |
| Celery | Execute background jobs |

## 🧠 Key Concepts Learned

| Concept | Description |
|---|---|
| Task Scheduling | Executing tasks at predefined times |
| Event-Driven Automation | Executing actions in response to events |
| Scheduler | Controls when a task executes |
| Cron Jobs | Schedule jobs on Unix-like systems |
| Windows Task Scheduler | Schedule programs on Windows |
| Logging | Record execution activities |
| Exception Handling | Handle errors during execution |
| Polling | Checking repeatedly for changes or events |
| Webhooks | Send event notifications between applications |

## 🔍 Scheduling vs Event-Driven Automation

| Task Scheduling | Event-Driven Automation |
|---|---|
| Executes at a predefined time | Executes when an event occurs |
| Time-based trigger | Event-based trigger |
| Daily reports | Form submissions |
| Cron Jobs | Webhooks |
| Windows Task Scheduler | FastAPI event handlers |

## 🛡️ Important Considerations

- Python-based schedulers require the process to remain running.
- Windows Task Scheduler can launch scripts independently at configured times.
- The computer must be available for scheduled execution.
- Logs help track successful and unsuccessful executions.
- Error handling is important for reliable automation.
- Scheduling and event-driven automation solve different problems.

## 📈 What I Learned

Through this lesson, I learned how to move beyond manually executing Python scripts and make programs execute automatically.

I understood the difference between time-based scheduling and event-driven automation.

I also explored how Python can generate reports, record execution logs, and integrate with operating system scheduling tools.