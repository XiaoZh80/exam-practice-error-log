# Manual Tests

> **Status: M2 checks completed; full acceptance scenarios remain untested.** Results below record observed behavior. Mark a test as passing only after running it and checking its actual output.

Full scenario definitions, including starting data, steps and expected results, are in PRD v1.2, Sections 9–10. Use a disposable working directory with no errors.tsv unless a scenario says otherwise.

## Platforms Tested

| Platform / Terminal | JDK Version | Date | Notes |

|---|---|---|---|

| Windows / PowerShell 5.1 | 26.0.1 | 2026-11-30 | Compiled with --release 17; M2 checks below passed. |

## Full Acceptance Results

These scenarios cover features beyond M2 and have not been completed.

| ID | Scenario | Branch / Build | Expected Result Summary | Actual Output | Result | Fixes |

|---|---|---|---|---|---|---|

| AC01 | Create and list the four-entry fixture | — | IDs 1–4 in order, all Unreviewed | — | Untested | — |

| AC02 | Summary and review | — | Chain rule count is 2, then 1 after reviewing ID 1; tied counts use alphabetical topic order | — | Untested | — |

| AC03 | Restart and continued identity | — | Data persists; next Add is ID 5; repeated or unknown review changes nothing | — | Untested | — |

| AC04 | Filter after adding ID 5 | — | Matching ID sets agree with the PRD; file bytes remain unchanged | — | Untested | — |

| AC05 | Summary for fully reviewed course | — | Psychology initially shows only emotion; no unreviewed topics remain after all entries are reviewed | — | Untested | — |

| AC06 | Input and read-only edge cases | — | Readable messages, appropriate re-prompts and no crashes; read-only actions do not rewrite storage | — | Untested | — |

| AC07 | Storage and ID boundaries | — | Invalid files stop startup without changes; failed saves do not update memory or report success | — | Untested | — |

## M2 — Menu and In-Memory Add Checks

Build: local M2 working version on main, before the M2 commit.

Environment: Windows PowerShell 5.1 with JDK 26.0.1.

### Compilation

Command:

    javac --release 17 -d out src/Main.java src/ErrorEntry.java

Actual result: returned to the PowerShell prompt without compiler errors.

Result: PASS.

### Startup

Command:

    java -cp out Main

Actual output:

    Exam Practice Error Log

    Entries are kept in memory only for now.

    1. Add a mistake

    0. Exit

    Choose an option:

Result: PASS.

### Add the First Entry

Input:

    Menu choice: 1

    Course: Calculus I

    Topic: Chain Rule

    Note: Practice Q7

Actual output:

    Mistake added. ID: 1

The menu appeared again.

Result: PASS.

### Reject a Blank Course and Add the Second Entry

Input:

    Menu choice: 1

    Course: [pressed Enter without typing]

Actual output:

    This field cannot be blank.

    Course:

Then entered:

    Course: Psychology

    Topic: Memory

    Note: Practice 1, Q5

Actual output:

    Mistake added. ID: 2

The menu appeared again. The blank input did not consume an ID.

Result: PASS.

### Reject an Invalid Menu Choice

Input:

    Menu choice: 9

Actual output:

    Invalid choice.

The menu appeared again.

Result: PASS.

### Exit Normally

Input:

    Menu choice: 0

Actual output:

    Goodbye.

The application exited and returned to the PowerShell prompt.

Result: PASS.

### Current Limitations

- Entries currently exist only in memory and are lost when the application exits.

- File persistence is planned for M4.

- Listing, reviewing, topic summaries and filtering are not implemented yet.

- These checks do not establish that the full AC01–AC07 scenarios pass.

- Tab rejection, whitespace trimming, blank topic/note handling and end-of-input behavior have not yet been tested.

## Release Checks

| Check | Result |

|---|---|

| MVP regression on feature/filter-mistakes | Untested |

| Full acceptance run on merged main | Untested |

| Fresh-clone README check, under five minutes with prerequisites installed | Untested |

## M3 — Automated Add/List checks

Seven isolated checks passed on Linux with JDK 17.0.21.1. See [m3.json](results/m3.json) for inputs and actual output. List now uses one logical line per entry, matching the specified format. The full four-entry Add/List fixture, empty list, field validation, Unicode, and incomplete input were checked. Later-feature scenarios remained pending at this milestone.

## M4 — Persistence

31 isolated checks passed on Linux / JDK 17.0.21.1. See [m4.json](results/m4.json). Includes restart and ID continuation, exact TSV format, missing/empty files, malformed-file preservation, LF/CRLF, Unicode, trim-on-load without rewriting, int ID limits, and an interactive failed Add with unchanged memory/ID followed by successful retry. The storage harness also checks failed replacement and temporary-file cleanup. Atomic-move fallback on an unsupported filesystem remains untested.

## M5 — Review

35 checks passed on Linux / JDK 17.0.21.1; [m5.json](results/m5.json) contains transcripts. Review persists only the selected status. Repeated, unknown and invalid IDs preserve bytes and modification time. Interactive failed Review leaves memory unchanged, then succeeds after the destination is restored.

## M6 — Summary

38 checks passed on Linux / JDK 17.0.21.1; see [m6.json](results/m6.json). Summary combines case-insensitive topics, ranks by descending unreviewed count and alphabetical ties, reflects Review immediately, and excludes reviewed/other-course entries. Empty, unknown-course and EOF paths passed.

## M7 — MVP regression

The full MVP harness completed 38 checks with zero failures on Linux / JDK 17.0.21.1 (see m6.json). Startup, Add, List, Review, Summary, restart, validation and save-failure recovery were exercised. Filtering was not yet implemented at this point. The next check clones this committed MVP into a separate directory and follows the documented compile/run path.

## F1 — Filter and MVP regression on the feature branch

56 checks passed with zero failures on Linux / JDK 17.0.21.1 before merging. [feature-branch.json](results/feature-branch.json) records inputs, outputs, failure injection and Java source hashes. The [fresh MVP clone report](results/mvp-fresh-clone.json) separately records 38 passing checks before filtering began.

The Filter cases returned IDs [1,2,3,4,5], [2,3,5], [1,2], [1], and [] as specified. Exact matching excluded the substring rule. Combined criteria, status re-prompts, optional fields, case/space normalization and EOF were exercised. Read-only actions preserved file bytes and modification time. The complete Add/Review/Summary/restart journey passed on the same branch.

The complete final version remains untested on native Windows. The early manual Windows results above remain historical evidence, not a claim that later code was run there.
