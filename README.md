# Exam Practice Error Log

A small Java terminal app that records missed practice questions and ranks topics by their remaining unreviewed mistakes.

A project by Xiao Zhou.

## The Problem

Practice mistakes get scattered across worksheets, notes, and browser tabs. Before an exam, it can be hard to remember what went wrong or which topics need another look.

Exam Practice Error Log keeps those mistakes in one local file. It counts unreviewed entries by topic, giving the next study session a clear starting point.

## How It Works

The app loads saved entries from `errors.tsv` before displaying the menu.

1. **Add a mistake:** enter a course, topic, and short note.
2. **List mistakes:** view entries with their IDs and review statuses.
3. **Mark reviewed:** mark an entry reviewed after revisiting the original question.
4. **Show topic summary:** rank a course’s topics by their unreviewed entry counts.
5. **Filter mistakes:** find entries by course, topic, and review status.
6. **Exit:** close the app.

Successful Add and Review actions are saved automatically, so entries and review statuses remain after restarting.

![System diagram](system-diagram.png)

### Main Components

- **Main.java:** handles the menu, input, actions, and active list of entries.
- **ErrorEntry.java:** represents one mistake and provides field and ID validation.
- **ErrorStorage.java:** validates, loads, and saves the TSV file.
- **errors.tsv:** stores entries locally.

## Tech Stack

- Java 17 compatible source
- Java standard library only
- `Scanner` for terminal input
- `ArrayList` for entries in memory
- `HashMap` and sorting for topic summaries
- Local UTF-8 tab-separated storage
- Git and GitHub

No Maven, Gradle, database, account, API key, or internet connection is required to run the app.

## Setup and Usage

### Prerequisites

Install:

- Git
- JDK 17 or a newer JDK that supports `--release 17`

Make sure Git, Java, and the Java compiler are available:

```bash
git --version
java -version
javac -version
```

### Clone the Repository

```bash
git clone https://github.com/XiaoZh80/exam-practice-error-log.git
cd exam-practice-error-log
```

### Compile and Run

From the repository root, run these commands in PowerShell or Bash:

```bash
javac --release 17 -encoding UTF-8 -d out src/Main.java src/ErrorEntry.java src/ErrorStorage.java
java -cp out Main
```

On Windows, you can alternatively compile and launch with:

```powershell
.\run.bat
```

The menu is:

```text
1. Add a mistake
2. List mistakes
3. Mark a mistake reviewed
4. Show topic summary
5. Filter mistakes
6. Exit
```

Compiled files are placed in `out/`.

When launching Java directly, run it from the repository root because `errors.tsv` is read and written relative to the current working directory. The Windows launcher changes to the project folder automatically.

A missing log starts empty. The file is created when the first entry is successfully saved.

### Example Input and Output

Starting with an empty log, choose **1** and enter:

```text
Course: Calculus I
Topic: Chain Rule
Note: Practice 2 Q7
Saved entry 1.
```

Choose **2**:

```text
ID: 1 | Course: Calculus I | Topic: Chain Rule | Note: Practice 2 Q7 | Status: Unreviewed
```

Choose **4** and enter `Calculus I`:

```text
chain rule: 1 unreviewed
```

Choose **3** and enter ID `1`:

```text
Marked entry 1 reviewed.
```

Choose **2** again:

```text
ID: 1 | Course: Calculus I | Topic: Chain Rule | Note: Practice 2 Q7 | Status: Reviewed
```

Choose **6** to exit. After restarting, the entry still appears as reviewed.

### Filtering

Choose **5** and answer the prompts:

```text
Course (blank for any): Calculus I
Topic (blank for any): Chain Rule
Status (any/reviewed/unreviewed): reviewed
```

This returns reviewed Chain Rule entries from Calculus I.

- Blank course or topic includes any value.
- Status must be `any`, `reviewed`, or `unreviewed`.
- Matching ignores case and surrounding spaces.
- Course and topic use exact matches rather than partial matches.
- All selected conditions must match.
- Filtering does not change the log.

## Data and Behavior

Each entry contains an ID, course, topic, note, and reviewed flag.

- IDs are stable positive integers. New IDs use the largest existing ID plus one.
- Course, topic, and note are required.
- Surrounding spaces are trimmed.
- Tabs and line breaks are not allowed inside stored fields.
- Review is one-way. This version has no deletion or undo-review.
- Reviewed means revisited, not mastered.
- Repeated mistakes count as separate entries.
- Summary counts unreviewed entries, not error rates or exam scores.
- Topics are ranked by count, highest first, with alphabetical ordering for ties.
- Missing, empty, and header-only files start an empty log.
- Invalid saved files stop startup with an explanation instead of being silently repaired or overwritten.
- Loading and read-only actions do not rewrite the saved file.
- Add and Review save a proposed list before replacing the active list in memory.
- Saving writes a temporary file before replacing the destination.
- An atomic replacement is attempted first. A non-atomic replacement is used when atomic moves are unsupported.
- End of input exits without completing a partially entered action.
- Run one instance at a time because simultaneous writers could overwrite each other’s changes.

The TSV header contains these columns, separated by actual tabs:

```text
id    course    topic    note    reviewed
```

Review flags are stored as lowercase `true` or `false`.

Git ignores compiled files, `out/`, personal `errors.tsv` files, and temporary `errors-*.tmp` files.

## Source and Planning

- [Main.java](src/Main.java)
- [ErrorEntry.java](src/ErrorEntry.java)
- [ErrorStorage.java](src/ErrorStorage.java)
- [Feature-prioritization matrix](docs/feature-prioritization-matrix.md)
- [Manual test notes](tests/manual-tests.md)
- [Development notes](docs/development-notes.md)
- [Planning assets](docs/README.md)

The development notes describe implementation changes, AI assistance, and the limits of the test evidence.

## Testing

The automated suite passed 56 checks on the filtering branch, merged main, and a fresh local clone using Linux and JDK 17.

Checks cover:

- Adding and listing entries
- Reviewing entries
- Topic summaries and ordering
- Filtering
- Persistence across restarts
- Invalid input
- Malformed saved files
- ID boundaries
- Failed saves
- Read-only actions preserving the saved file

The completed app was also manually checked on Windows PowerShell 5.1 with JDK 26.0.1. Checks confirmed that the launcher worked, entries survived restarting, review statuses persisted, summaries counted unreviewed entries, and filtering returned the expected entry.

### Run the Automated Checks

With Python 3.9 or newer installed:

```bash
python tests/run_tests.py
```

Python is only required for this optional test harness. Running the app requires Java.

The harness recompiles the source and uses disposable directories, leaving personal logs untouched. Automated results are stored in `tests/results/`.

A fresh local clone was tested with Git and the JDK already installed. The final fresh-clone setup check from GitHub remains pending.

The unsupported-filesystem atomic-move fallback and power-loss recovery have not been tested.

## Roadmap

### MVP

- [x] M1: Set up the public repository, README, priorities, and ignore rules
- [x] M2: Build the terminal menu and in-memory Add
- [x] M3: List entries with IDs
