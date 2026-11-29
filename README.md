# Exam Practice Error Log

A small Java terminal app that logs missed practice questions and shows which topics in a course still have the most unreviewed mistakes.

> \*\*Status: early development (milestone M1, repository setup).\*\* No application code exists yet. The app cannot be compiled or run until milestone M2. This README describes the planned App v1.0 and will be updated as each milestone is finished.

This is a personal project by Xiao Zhou. The behaviour it targets is specified in PRD v1.2.

## The Problem

Practice mistakes end up scattered across worksheets, notes and browser tabs. By exam week it's hard to remember what went wrong, or which topics still need another look. Exam Practice Error Log keeps those mistakes in one local file. It ranks topics by how many entries are still unreviewed, so the next study session starts with the topic with the most unreviewed mistakes instead of a guess.

## How It Works

Planned workflow for App v1.0:

1. **Add** a mistake: course, topic and a short note (for example, a practice-set reference such as `Practice 2 Q7`).
2. **List** every entry with its ID and status (`Unreviewed` or `Reviewed`).
3. **Mark reviewed** by ID after revisiting the original question outside the app.
4. **Show topic summary** for one course, ranking topics by unreviewed count.
5. **Filter** entries by course, topic and review status *(planned enhancement, built on its own branch after the MVP)*.
6. **Exit.** Every successful change is already saved to `errors.tsv`, so the log is still there after a restart.

**System diagram:** *pending.* The owner will draw it in a diagramming tool (for example draw.io), export it to `docs/system-diagram.png` and keep the editable source in `docs/`.

<!-- Replace the line above with this once the image exists:
!\[System diagram](docs/system-diagram.png)

### Design notes

* **Review is one-way.** Marking an entry reviewed keeps the entry and its note. This release has no undo-review and no deletion.
* **Topic counts are unreviewed log entries.** They are not error rates or exam scores, and "reviewed" means "revisited", not "mastered". Repeated mistakes count as separate entries.
* **Offline and local.** All data stays in `errors.tsv` in the folder you run the app from. There are no accounts, no cloud sync and no network access.
* **One instance at a time.** Two copies of the app writing the same file could overwrite each other's changes.

## Tech Stack

* Java 17 compatible source, standard library only (no Maven, Gradle or external libraries)
* Git for version control
* A plain terminal (Windows PowerShell or Bash)
* Local UTF-8 tab-separated storage (`errors.tsv`)

## Setup and Usage

> \*Pending: no source files exist yet, so none of the compile commands below work today. The clone URL is a placeholder until the public repository exists.\*

**Prerequisites:** JDK 17 or newer, and Git.

```bash
git clone https://github.com/XiaoZh80/exam-practice-error-log.git   # placeholder URL, pending
cd exam-practice-error-log
```

**M2–M3 (available from M2):** only `Main.java` and `ErrorEntry.java` exist, and entries are kept in memory, so nothing is saved when the app exits.

```bash
javac --release 17 -d out src/Main.java src/ErrorEntry.java
java -cp out Main
```

**From M4 onward:** `ErrorStorage.java` adds saving to and loading from `errors.tsv`, so all three files are compiled together.

```bash
javac --release 17 -d out src/Main.java src/ErrorEntry.java src/ErrorStorage.java
java -cp out Main
```

Always run the app from the repository root, because `errors.tsv` is read and written in the current working directory.

*Example input and output: pending until the app runs.*

## Repository Layout

```
exam-practice-error-log/
├── README.md
├── .gitignore
├── src/                 Java sources: Main and ErrorEntry (M2), ErrorStorage (M4)
├── tests/
│   └── manual-tests.md  Acceptance scenarios and recorded results
└── docs/
    ├── README.md                         Index of planning assets and their status
    └── feature-prioritization-matrix.md  Draft, pending owner review
```

Ignored by Git: `out/`, `\*.class`, `errors.tsv` (personal data) and `errors-\*.tmp`.

Planning assets: [feature-prioritization matrix](docs/feature-prioritization-matrix.md) *(draft, pending owner review)*.

## Roadmap

MVP (required for App v1.0)

* \[ ] M1: Repository, folders, initial README, planning assets and ignore rules *(in progress: local scaffold done; stays unchecked until the repository is public and the feature-prioritization matrix is completed)*
* \[ ] M2: Terminal menu and in-memory Add with `ErrorEntry`
* \[ ] M3: List entries with IDs and review status
* \[ ] M4: TSV loading and saving with validation
* \[ ] M5: Mark a mistake reviewed by ID
* \[ ] M6: Rank unreviewed topics by course
* \[ ] M7: Full MVP checks and documentation

Release enhancement (required for App v1.0)

* \[ ] F1: Filter by course, topic and review status on `feature/filter-mistakes`
* \[ ] R1: Merge, update docs, record the demo and verify the release from a fresh clone

Future (not in App v1.0)

* \[ ] Dates on entries, with weekly summaries
* \[ ] Editing saved entry text

## Demo

*Pending: a 3–4 minute walkthrough video will be linked here after release.*

