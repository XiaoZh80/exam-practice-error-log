# Exam Practice Error Log

A Java terminal app that records missed practice questions and ranks topics by their remaining unreviewed mistakes.

## The Problem

Practice mistakes often get scattered across worksheets, notes, and browser tabs. Before an exam, it can be difficult to remember which questions went wrong and which topics still need attention.

Exam Practice Error Log keeps those mistakes in one local file. Its topic summary provides a starting point for the next study session by showing which topics have the most unreviewed entries.

## How It Works

The app loads saved entries from `errors.tsv` before displaying the menu.

Available actions:

1. **Add a mistake:** enter a course, topic, and note.
2. **List mistakes:** display entries with their IDs and review statuses.
3. **Mark reviewed:** mark an entry reviewed after revisiting the original question.
4. **Show topic summary:** rank unreviewed topics within a course.
5. **Filter mistakes:** find entries by course, topic, and review status.
6. **Exit:** close the app.

Successful Add and Review actions are saved automatically. Entries and review statuses remain available after restarting.

![System diagram](system-diagram.png)

### Main Components

- **Main.java:** menu, input, actions, and entries in memory.
- **ErrorEntry.java:** one mistake, its fields, and shared validation.
- **ErrorStorage.java:** loading, validating, and saving the TSV file.
- **errors.tsv:** local saved data.

## Tech Stack

- Java 17 compatible source
- Java standard library only
- `Scanner` for terminal input
- `ArrayList` for entries in memory
- `HashMap` and sorting for topic summaries
- Local UTF-8 tab-separated storage
- Git and GitHub

No Maven, Gradle, database, account, or internet connection is needed to run the app.

## Setup and Usage

### Prerequisites

Install:

- Git
- JDK 17 or a newer JDK that supports `--release 17`

Both `java` and `javac` must be available on PATH.

Check the installations:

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

On Windows, the included launcher can compile and start the app:

```powershell
.\run.bat
```

The menu displays:

```text
1. Add a mistake
2. List mistakes
3. Mark a mistake reviewed
4. Show topic summary
5. Filter mistakes
6. Exit
```

Compiled files are stored in `out/`.

When launching Java directly, run it from the repository root so it uses the expected `errors.tsv` file. The Windows launcher changes to the project folder automatically.

A missing data file is created on the first successful save.

### Example Input and Output

With an empty log, choose **1** and enter:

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

Listing the entries again shows:

```text
ID: 1 | Course: Calculus I | Topic: Chain Rule | Note: Practice 2 Q7 | Status: Reviewed
```

Choose **6** to exit. Restarting and listing entries retains the reviewed status.

### Filtering

Choose **5** and enter:

```text
Course (blank for any): Calculus I
Topic (blank for any): Chain Rule
Status (any/reviewed/unreviewed): reviewed
```

This displays reviewed Chain Rule entries from Calculus I.

Filtering rules:

- Blank course or topic includes any value.
- Status must be `any`, `reviewed`, or `unreviewed`.
- Matching ignores capitalization and surrounding spaces.
- Course and topic require exact matches rather than partial matches.
- All selected conditions must match.
- Filtering does not change the saved file.

## Data and Behavior

### Entries and Review

Each entry contains an ID, course, topic, note, and reviewed flag.

- IDs are stable positive integers.
- New IDs use the largest existing ID plus one.
- Course, topic, and note are required.
- Surrounding spaces are trimmed.
- Tabs and line breaks are not allowed inside stored fields.
- Repeated mistakes count as separate entries.
- Review is one-way, with no deletion or undo-review.
- Reviewed means revisited, not mastered.

### Topic Summary

Summary counts only unreviewed entries within the selected course.

Course and topic comparisons ignore capitalization and surrounding spaces. Topics are ranked by count from highest to lowest, with alphabetical ordering for ties.

These counts represent logged mistakes, not error rates or exam scores.

### Storage

Entries are saved in `errors.tsv` using UTF-8 encoding.

The file has five tab-separated columns:

```text
id    course    topic    note    reviewed
```

The actual separators are tabs. Review flags are lowercase `true` or `false`.

Missing, empty, and header-only files start an empty log. Invalid headers, malformed rows, duplicate IDs, and invalid values stop startup with an explanation.

Loading and viewing entries do not rewrite the file. Surrounding spaces in loaded text are trimmed in memory and written on the next successful change.

Saving validates a proposed list and writes a temporary file before replacing the destination. The active list in memory changes only after saving succeeds. A failed Add does not consume an ID.

Atomic replacement is attempted first. If atomic moves are unsupported, a regular replacement is attempted.

Run one instance at a time because simultaneous writers could overwrite each other's changes.

## Source Files

- [Main.java](src/Main.java)
- [ErrorEntry.java](src/ErrorEntry.java)
- [ErrorStorage.java](src/ErrorStorage.java)

Generated class files, `out/`, personal `errors.tsv` files, and temporary save files are ignored by Git.

## Planning and Test Documentation

- [Feature-prioritization matrix](docs/feature-prioritization-matrix.md)
- [Manual test notes](tests/manual-tests.md)
- [Planning assets](docs/README.md)
- [Development notes](docs/development-notes.md)

## Testing

The automated suite passed 56 checks on the filtering branch, merged main, and a fresh local clone using Linux and JDK 17.

Coverage includes:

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

Manual checks on Windows PowerShell 5.1 with JDK 26.0.1 confirmed launching, adding, listing, reviewing, summaries, filtering, and persistence after restarting.

### Run the Automated Tests

With Python 3.9 or newer installed:

```bash
python tests/run_tests.py
```

Python is required only for the optional test harness. The app itself requires Java.

Tests compile the Java sources and use disposable directories without changing the personal log. Detailed automated results are available in `tests/results/`.

The final fresh-clone check from GitHub remains pending. The unsupported-filesystem atomic-move fallback and recovery from power loss have not been tested.

## Roadmap

### MVP

- [x] Set up the repository, README, feature priorities, and ignore rules
- [x] Build the terminal menu and in-memory Add
- [x] List entries with IDs and review statuses
- [x] Add validated TSV loading and saving
- [x] Mark entries reviewed by ID
- [x] Rank unreviewed topics by course
- [x] Complete MVP regression checks and setup documentation

### Planned Enhancement

- [x] Implement filtering on `feature/filter-mistakes`
- [x] Verify filtering and the original MVP before merging
- [x] Merge filtering into main
- [x] Repeat automated checks on main and a fresh local clone

### Release Tasks

- [x] Publish the completed code and feature branch
- [x] Manually check the main workflow on Windows
- [x] Upload the system diagram image
- [ ] Include the editable diagram source
- [ ] Confirm the diagram displays in the README
- [ ] Record and link the 3–4 minute walkthrough
- [ ] Verify setup from a fresh GitHub clone
- [ ] Complete the final documentation review

### Future Improvements

- [ ] Add dates and weekly summaries
- [ ] Allow editing saved entry text

## Demo

Video walkthrough coming soon.

The walkthrough will demonstrate the main features, persistence, code structure, and development decisions.
