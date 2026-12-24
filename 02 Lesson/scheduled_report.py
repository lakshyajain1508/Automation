
from pathlib import Path
from datetime import datetime
import logging

# ==========================================
# PROJECT 02: AUTOMATED DAILY REPORT
# ==========================================

# 1. Define project directories

BASE_DIR = Path(__file__).resolve().parent

INPUT_DIR = BASE_DIR / "input_files"
REPORT_DIR = BASE_DIR / "reports"
LOG_DIR = BASE_DIR / "logs"


# ==========================================
# 2. SET UP LOGGING
# ==========================================

def setup_logging():

    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=str(LOG_DIR / "automation.log"),
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )


# ==========================================
# 3. GENERATE DAILY REPORT
# ==========================================

def generate_daily_report():

    # Create required directories
    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    # Get current date and time
    current_time = datetime.now()

    # Collect files from input folder
    files = sorted(
        file.name
        for file in INPUT_DIR.iterdir()
        if file.is_file()
    )

    # Prepare report filename
    report_name = (
        f"daily_report_{current_time:%Y-%m-%d}.txt"
    )

    report_path = REPORT_DIR / report_name

    # Prepare report content
    report_content = [
        "AUTOMATED DAILY REPORT",
        "=" * 35,
        f"Date: {current_time:%Y-%m-%d}",
        f"Time: {current_time:%H:%M:%S}",
        f"Total files received: {len(files)}",
        "",
        "FILE DETAILS",
        "-" * 35
    ]

    # Add file names
    if files:

        for index, filename in enumerate(files, start=1):
            report_content.append(
                f"{index}. {filename}"
            )

    else:
        report_content.append("No files found.")

    report_content.extend([
        "",
        "Report generated successfully."
    ])

    # Save report
    report_path.write_text(
        "\n".join(report_content),
        encoding="utf-8"
    )

    # Record success
    logging.info(
        f"Daily report generated: {report_name}"
    )

    print("Daily report generated successfully!")
    print(f"Report location: {report_path}")


# ==========================================
# 4. MAIN FUNCTION
# ==========================================

def main():

    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    setup_logging()

    try:

        print("Starting scheduled automation...")

        generate_daily_report()

        print("Automation completed!")

    except Exception:

        logging.exception(
            "Daily report generation failed"
        )

        raise


# ==========================================
# 5. PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":

    main()
