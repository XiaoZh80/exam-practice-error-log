# \# Exam Practice Error Log

# 

# A small Java terminal app for logging missed practice questions and identifying topics that need more review.

# 

# > \*\*Status: early development — M2 implemented and basic checks passed.\*\* The app currently supports a terminal menu and adding mistakes with unique IDs and input validation. Entries are stored in memory and are lost when the app exits. Listing, file storage, review tracking, summaries and filtering are planned.

# 

# This is a personal project by Xiao Zhou. The planned App v1.0 behavior is specified in PRD v1.2.

# 

# \## The Problem

# 

# Practice mistakes end up scattered across worksheets, notes and browser tabs. By exam week, it can be hard to remember what went wrong or which topics need another look.

# 

# Exam Practice Error Log aims to keep those mistakes in one local file and rank topics by their number of unreviewed entries. This helps users decide where to start their next study session.

# 

# \## How It Works

# 

# \### Available Now

# 

# 1\. Start the app to open the terminal menu.

# 2\. Choose \*\*1\*\* to add a mistake.

# 3\. Enter a course, topic and short note.

# 4\. The app assigns a unique ID and an initial Unreviewed status.

# 5\. Add more entries or choose \*\*0\*\* to exit.

# 

# Blank fields and tabs are rejected. Invalid menu choices display an error and return to the menu.

# 

# \*\*Current limitation:\*\* entries exist only during the current session. Exiting the app discards them.

# 

# \### Planned App v1.0 Workflow

# 

# \- \*\*Add:\*\* record a course, topic and note.

# \- \*\*List:\*\* display every entry with its ID and review status.

# \- \*\*Mark reviewed:\*\* update an entry after revisiting the original question outside the app.

# \- \*\*Summary:\*\* rank topics within one course by unreviewed count.

# \- \*\*Filter:\*\* find entries by course, topic and review status.

# \- \*\*Persistence:\*\* save successful changes to errors.tsv and load them at startup.

# 

# Filtering will be developed on its own feature branch after the MVP works.

# 

# \### System Diagram

# 

# Pending. Xiao Zhou will create the diagram in a diagramming tool, export it to `docs/system-diagram.png`, and keep the editable source in `docs/`.

# 

# The diagram will be embedded here when available and updated to match the implementation.

# 

# \### Design Decisions

# 

# \- \*\*Review is one-way.\*\* The planned release keeps reviewed entries and their notes. Deletion and undo-review are outside its scope.

# \- \*\*Counts represent log entries.\*\* Topic counts are not error rates or exam scores. Repeated mistakes count as separate entries.

# \- \*\*Reviewed means revisited.\*\* It does not mean the topic has been mastered.

# \- \*\*Offline and local.\*\* The app uses no accounts, cloud services or network access.

# \- \*\*One instance at a time.\*\* Once file storage is implemented, two copies writing the same file could overwrite each other's changes.

# 

# \## Tech Stack

# 

# \- Java 17 compatible source

# \- Java standard library only

# \- Scanner for terminal input

# \- ArrayList for the current in-memory collection

# \- Git and GitHub for version control

# \- Windows PowerShell or another terminal

# \- Planned local UTF-8 TSV storage in errors.tsv

# \- No Maven, Gradle or external libraries

# 

# \## Setup and Usage

# 

# \### Prerequisites

# 

# Install:

# 

# \- JDK 17 or newer, including the javac compiler

# \- Git

# 

# Check your installation:

# 

# ```bash

# java -version

# javac -version

# git --version

# ```

# 

# \### Clone the Repository

# 

# ```bash

# git clone https://github.com/XiaoZh80/exam-practice-error-log.git

# cd exam-practice-error-log

# ```

# 

# \### Compile and Run the Current Version

# 

# Run these commands from the repository root:

# 

# ```bash

# javac --release 17 -d out src/Main.java src/ErrorEntry.java

# java -cp out Main

# ```

# 

# The compile command places generated class files in `out/`.

# 

# The current version has been checked on Windows PowerShell 5.1 with JDK 26.0.1, compiling with `--release 17`. A separate run on JDK 17 has not yet been performed.

# 

# \### Example Session

# 

# The following example shows observed input and output:

# 

# ```text

# Exam Practice Error Log

# Entries are kept in memory only for now.

# 

# 1\. Add a mistake

# 0\. Exit

# Choose an option: 1

# Course: Calculus I

# Topic: Chain Rule

# Note: Practice Q7

# Mistake added. ID: 1

# 

# 1\. Add a mistake

# 0\. Exit

# Choose an option: 0

# Goodbye.

# ```

# 

# Entries are lost on exit until file storage is implemented in M4.

# 

# \## Repository Layout

# 

# \- `README.md` — project overview, setup instructions and roadmap

# \- `.gitignore` — excludes generated files and personal log data

# \- `src/Main.java` — terminal menu, input validation and in-memory Add

# \- `src/ErrorEntry.java` — one mistake's ID, course, topic, note and review status

# \- `tests/manual-tests.md` — acceptance scenarios and observed test results

# \- `docs/README.md` — index of planning assets

# \- `docs/feature-prioritization-matrix.md` — reviewed feature priorities

# 

# `src/ErrorStorage.java` is planned for M4 and does not exist yet.

# 

# Git ignores `out/`, `\*.class`, `errors.tsv` and `errors-\*.tmp`, along with common editor and operating-system files.

# 

# Once storage is implemented, errors.tsv will be read and written in the current working directory. Run the app from the repository root to use a consistent location.

# 

# \## Planning

# 

# The \[feature-prioritization matrix](docs/feature-prioritization-matrix.md) has been reviewed and approved by Xiao Zhou.

# 

# It separates the MVP, scheduled improvements, tasks handled by the Java standard library and excluded ideas.

# 

# \## Testing

# 

# Observed M2 checks passed for:

# 

# \- Compilation with --release 17

# \- Startup and menu display

# \- Adding two entries with IDs 1 and 2

# \- Rejecting a blank course and prompting again

# \- Rejecting an invalid menu choice

# \- Exiting normally

# 

# Full acceptance scenarios and additional edge cases remain untested. See \[manual test results](tests/manual-tests.md) for details.

# 

# \## Roadmap

# 

# \### MVP

# 

# \- \[x] M1: Repository, folders, initial README, feature-prioritization matrix and ignore rules

# \- \[x] M2: Terminal menu and in-memory Add with ErrorEntry

# \- \[ ] M3: List entries with IDs and review status

# \- \[ ] M4: TSV loading and saving with validation

# \- \[ ] M5: Mark a mistake reviewed by ID

# \- \[ ] M6: Rank unreviewed topics by course

# \- \[ ] M7: Full MVP checks and documentation

# 

# \### App v1.0 Enhancement and Release

# 

# \- \[ ] F1: Filter by course, topic and review status on feature/filter-mistakes

# \- \[ ] Verify filtering works and the original MVP still works before merging

# \- \[ ] R1: Merge, update documentation, record the demo and verify a fresh clone

# 

# \### Future Possibilities

# 

# \- \[ ] Dates on entries with weekly summaries

# \- \[ ] Editing saved entry text

# 

# \## Demo

# 

# Pending. A 3–4 minute walkthrough video will be linked here after release.

