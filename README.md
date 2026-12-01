# Exam Practice Error Log

A small Java terminal app that records missed practice questions and ranks topics by their remaining unreviewed mistakes.

> **Status: software implemented; release assets pending.** Add, List, Review, Summary, Filter and persistence work. The feature branch, merged main and a fresh local clone each passed 56 automated checks, including the original MVP. The owner-created diagram, recorded demo, final Windows run and publication remain pending.

A personal project by Xiao Zhou.

## The Problem

Practice mistakes get scattered across worksheets, notes and browser tabs. Before an exam, it can be hard to remember what went wrong or which topics need another look. This app keeps a local log and counts unreviewed entries by topic so the next study session has a clear starting point.

## How It Works

The app loads `errors.tsv` before showing the menu. Add a course, topic and note, list the entries, revisit the original question outside the app, then mark its ID reviewed. Summary ranks unreviewed topics within one course. Filter shows full entries matching optional course/topic criteria and a required review status. Successful Add and Review actions are saved before confirmation, so they survive a restart.

Release menu:

```text
1. Add a mistake
2. List mistakes
3. Mark a mistake reviewed
4. Show topic summary
5. Filter mistakes
6. Exit
```

**System diagram: pending.** Xiao Zhou will draw it in a diagramming tool, export `docs/system-diagram.png`, and keep the editable source in `docs/`. Once available, embed the exported image here. The diagram should match the released implementation.

## Tech Stack

- Java 17 compatible source; standard library only
- Scanner for terminal input and ArrayList for the active log
- HashMap and sorting for topic counts
- UTF-8 tab-separated file storage
- Git and GitHub
- No Maven, Gradle, database, server, API key or internet connection needed to run the app

## Setup and Usage

Install a JDK 17 or newer that supports `--release 17`, plus Git. Both `java` and `javac` must be on PATH.

```bash
java -version
javac -version
git --version
```

Clone and enter the repository:

```bash
git clone https://github.com/XiaoZh80/exam-practice-error-log.git
cd exam-practice-error-log
```

Compile and run from the repository root. These commands work in PowerShell and Bash:

```bash
javac --release 17 -encoding UTF-8 -d out src/Main.java src/ErrorEntry.java src/ErrorStorage.java
java -cp out Main
```

The compile step produces files in `out/`. Keep running from this directory because `errors.tsv` is resolved relative to the current working directory. No data file is created until the first successful change.

### Example

Choose Add and enter these fictional values:

```text
Course: Calculus I
Topic: Chain Rule
Note: Practice 1 Q4
Saved entry 1.
```

Choose List:

```text
ID: 1 | Course: Calculus I | Topic: Chain Rule | Note: Practice 1 Q4 | Status: Unreviewed
```

Summary for `calculus i` shows:

```text
chain rule: 1 unreviewed
```

Review ID `1`, then choose **6** to exit and restart. List retains that entry with `Status: Reviewed`.

Choose **5** to filter. Blank course and topic mean any; enter `any`, `reviewed` or `unreviewed` for status. Matching ignores case and surrounding spaces, uses exact labels rather than substrings, and applies all criteria together. Blank status is invalid and prompts again. For example, course `calculus i`, topic `CHAIN RULE`, status `reviewed` returns entry 1 after that review.

On Windows, you can also double-click `run.bat` from the extracted project folder to compile and launch. The batch launcher still needs a JDK on PATH; its native Windows execution is pending verification.

## Data and Behavior

- IDs are stable positive integers; new IDs use the largest existing ID plus one. The ID limit blocks Add while keeping other actions available.
- Course, topic and note are required. Surrounding spaces are trimmed; capitalization and internal spacing are retained. Tabs and line breaks are not valid stored field content.
- Review is one-way. Entries are retained, with no deletion or undo-review.
- Summary compares course and topic labels without case sensitivity and ranks counts descending, then topic names alphabetically for ties.
- Counts measure unreviewed log entries, not error rates or exam scores. Reviewed means revisited, not mastered. Repeated mistakes are separate entries.
- Missing, zero-byte and header-only logs start empty. Wrong headers, blank data rows, invalid IDs, duplicate IDs, wrong column counts and invalid flags stop startup with an explanation. Invalid files are not silently repaired or overwritten.
- Loaded text is trimmed in memory without rewriting the file. The next successful change writes the canonical values.
- Saves validate the proposed list, write a temporary file in the same directory, close it, then replace the destination. Memory and the next ID change only after successful saving.
- An atomic move is attempted first. If the filesystem specifically reports that atomic moves are unsupported, replacement is retried without that option. This fallback is not a backup or a guarantee against every disk/power failure.
- Read-only actions and repeated or invalid Review do not rewrite the file. End-of-input exits without completing a partial action.
- All data stays offline. Run one instance at a time; simultaneous writers can overwrite each other's work. Back up personal logs yourself.

The TSV header is `id`, `course`, `topic`, `note`, `reviewed`, separated by actual tabs. Boolean values are lowercase `true` and `false`.

## Source and Planning

- `src/Main.java`: menu, prompts, actions and active state
- `src/ErrorEntry.java`: immutable entry, field/ID validation and reviewed copy
- `src/ErrorStorage.java`: TSV loading, validation and file replacement
- [Feature-prioritization matrix](docs/feature-prioritization-matrix.md)
- [Test evidence](tests/manual-tests.md)
- [Planning assets](docs/README.md)
- [Development notes](docs/development-notes.md)
- [Owner release checklist and walkthrough plan](docs/owner-release-checklist.md)

Git ignores generated class files, `out/`, personal `errors.tsv` files and `errors-*.tmp` files.

## Testing

Linux / JDK 17 automated evidence covers normal actions, persistence, invalid input, malformed logs, failed saves and filtering. Historical Windows / PowerShell 5.1 / JDK 26.0.1 checks cover early Add/List versions; the completed app has not yet been retested on Windows.

With Python 3.9+ available for the optional development harness:

```bash
python tests/run_tests.py
```

The harness recompiles the Java sources and uses disposable directories, leaving your personal log untouched. Historical --stage options belong to the corresponding older milestone snapshots; use the default full suite on the current code. The app itself needs only Java. Full transcripts and source hashes are in `tests/results/`. A fresh local clone reached the first working launch in 1.149 seconds with Git/JDK already installed; public GitHub verification still awaits publishing the completed commits. An unsupported-filesystem atomic-move fallback and power-loss recovery have not been tested.

## Roadmap

- [x] M1: Public repository, folders, initial README, priorities and ignore rules
- [x] M2: Menu and in-memory Add
- [x] M3: List entries with IDs and review status
- [x] M4: Validated TSV loading and saving
- [x] M5: Persistent one-way Review by ID
- [x] M6: Ranked topic Summary by course
- [x] M7: MVP regression checks and runnable documentation
- [x] F1: Filter by course, topic and status on `feature/filter-mistakes`
- [x] Verify the enhancement and MVP before merging
- [x] Merge the feature and repeat checks on main and a fresh local clone
- [ ] Owner-created system diagram and editable source
- [ ] Recorded demo and final Windows verification
- [ ] Publish and verify the complete release from GitHub

Future possibilities:

- [ ] Dates with weekly summaries
- [ ] Editing saved entry text

## Demo

Pending: Xiao Zhou will record and link a 3–4 minute walkthrough showing the app, persistence, code decisions and actual development history.
