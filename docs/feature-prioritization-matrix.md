# Feature-prioritization matrix

> **Status: draft, pending owner review.** Based on PRD v1.2. The value and effort ratings are first estimates; the owner should confirm or change them before M1 is marked complete.

**How to read it:** *Value* is how much a feature helps a student decide what to study next. *Effort* is a rough build cost for this project (Low, Medium or High). *Stage* says when the feature ships.

## MVP (must ship first)

These features are the smallest set that lets a student record a mistake, see what's outstanding and pick a topic to study. All of them are required before filtering work begins.

| Feature | Value | Effort | Stage | Why it's in the MVP |
|---|---|---|---|---|
| Terminal menu (FR01) | High | Low | M2 | Every other action is reached through it. |
| Add a mistake (FR02) | High | Low | M2 | Without capture there is no log. |
| List mistakes with status (FR03) | High | Low | M3 | Lets the student see and revisit every entry. |
| Save and load `errors.tsv` (FR07, DR01–DR03) | High | High | M4 | A log that disappears on exit is useless; strict validation protects the data. |
| Mark a mistake reviewed (FR04) | High | Medium | M5 | Separates done work from outstanding work without losing the note. |
| Topic summary by course (FR05) | High | Medium | M6 | Answers the core question: which topic has the most unreviewed mistakes? |
| Shared input validation (FR08) | Medium | Low | M2–M7 | Stops ordinary typos from crashing the app or corrupting data. |

## Planned improvements

| Feature | Value | Effort | Stage | Reasoning |
|---|---|---|---|---|
| Filter by course, topic and status (FR06) | High | Medium | F1, required for App v1.0 | Gives a focused view of entries, notes included, that Summary's counts can't show. Built on `feature/filter-mistakes` after the MVP works. |
| Dates on entries with weekly summaries | Medium | High | Future, not in App v1.0 | Useful for tracking progress over time, but needs a file-format change and migration of existing logs. |
| Edit saved entry text | Medium | Medium | Future, not in App v1.0 | Fixes typos in notes, but adds another data-changing path that must be saved and tested safely. |

## Functions the Java standard library provides

Using these instead of writing them by hand keeps the code short and the app free of external dependencies (NFR01).

| Need | Standard-library function | Used in |
|---|---|---|
| Read one line of keyboard input and detect end of input | `Scanner.nextLine()`, `Scanner.hasNextLine()` | Menu and all prompts |
| Trim and normalize text for comparisons | `String.trim()`, `String.toLowerCase(Locale.ROOT)` | Validation, Summary, Filter |
| Parse IDs safely | `Integer.parseInt` / `Long.parseLong` with `NumberFormatException` | Review, loading |
| Split TSV rows, keeping empty fields | `String.split("\t", -1)` | Loading |
| Read and write UTF-8 files | `Files.readAllLines`, `Files.newBufferedWriter`, `StandardCharsets.UTF_8` | Storage |
| Make the save-path parent known | `Path.toAbsolutePath().normalize().getParent()` | Saving |
| Replace the file safely | `Files.createTempFile`, `Files.move(..., ATOMIC_MOVE, REPLACE_EXISTING)` | Saving |
| Count and rank topics | `HashMap<String, Integer>`, `List.sort` with a `Comparator` | Summary |

## Excluded ideas (not in this release)

| Idea | Why it's excluded |
|---|---|
| Automatic grading of answers | The app records mistakes the student already found; checking answers is a different product. |
| Importing from websites or course platforms | Needs network access and site-specific parsing, which conflicts with offline use. |
| Accounts and cloud sync | One student on one computer doesn't need them; they would add security and privacy work. |
| Graphical user interface | A plain terminal is enough for the workflow and keeps the code small. |
| Database | A small local TSV file is simple to inspect and back up by hand. |
| Deleting entries | A wrong delete loses data with no undo; leaving entries in place keeps the history. |
| Undo-review | Review is deliberately one-way in this release, which keeps the status rules simple. |
