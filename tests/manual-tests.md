# Test Evidence

> **Status: all 56 automated checks passed on the filtering branch, merged main and a fresh local clone.** This is observed Linux / JDK 17 evidence. Native Windows verification of the completed version and public release verification remain pending.

## Environments

| Environment | Scope | Result |
|---|---|---|
| Windows PowerShell 5.1 / JDK 26.0.1, --release 17 | Xiao Zhou's early manual M2 and draft M3 checks, shown in screenshots | Passed for those earlier versions |
| Linux / JDK 17.0.21.1, --release 17 | Full software, Java storage harness, regression suite | 56 checks passed on each final run |
| Native Windows, completed version | Full acceptance suite and run.bat | Pending |
| Other Java versions / macOS | Full acceptance suite | Not tested |

Exact run timestamps, operating-system details, Java versions and source SHA-256 hashes are embedded in the result files. Test data is fictional and lives in disposable directories, not the owner's personal errors.tsv.

## Reproduce the Automated Checks

The app only needs Java. The optional test driver additionally requires Python 3.9+ and javac/java on PATH:

```bash
python tests/run_tests.py
```

It compiles with --release 17, launches the app using controlled inputs, verifies outputs and stored bytes, and invokes tests/StorageChecks.java. Use the default full suite on the current release source. The --stage options reproduce earlier milestone suites only when used with those milestone snapshots.

To write a new local report without overwriting the committed evidence:

```bash
python tests/run_tests.py --report out/my-test-results.json
```

## Current Acceptance Results

| ID | Scenario and expected behavior | Actual result | Evidence |
|---|---|---|---|
| AC01 | Add four fixture entries; List IDs 1–4 once in numeric order, all Unreviewed | Correct IDs, complete original text and statuses | Final reports: four-entry Add/List fixture |
| AC02 | Math Summary combines chain rule to 2; Review ID 1; count becomes 1 with alphabetical tie ordering | Correct counts/order; only ID 1 reviewed | Final reports: normalized Summary and targeted Review |
| AC03 | Restart retains entries/statuses; next Add gets ID 5; repeated/unknown Review makes no changes | Data retained, ID 5 assigned; repeated/unknown operations preserve bytes and mtime | Final reports: restart, persistent Review and integrated journey |
| AC04 | All filter combinations return the specified IDs; exact normalized matching; no file rewrite | Expected ID sets matched; substring rejected; bytes and mtime unchanged | Final reports: named AC04 cases |
| AC05 | Psychology Summary shows only emotion; no outstanding topics after reviewing it; List retains it | Correct empty and course-specific summaries; reviewed entry retained | Final reports: fully reviewed course |
| AC06 | Invalid input re-prompts or returns to menu without crashing; incomplete actions create no changes | Menu errors, blank required fields, raw tabs, whitespace/case, bad status, EOF at each action checked | Final reports: validation and EOF checks |
| AC07 | Reject malformed logs intact; handle empty files, failed saves and ID boundary | Tested file cases rejected before menu with file/line where available; failures preserve memory/ID; retry succeeds | Final reports plus StorageChecks stdout |

### Filter Fixture and Actual Results

Fixture: ID 1 Calculus I / Chain Rule / Practice 1 Q4 (Reviewed); ID 2 Calculus I / chain rule / Practice 2 Q7; ID 3 Calculus I / Implicit Differentiation / Practice 3 Q2; ID 4 Psychology / Emotion / Practice 1 Q6; ID 5 Calculus I / Limits / Practice 4 Q1. All except ID 1 are Unreviewed.

| Course | Topic | Status | Expected IDs | Actual IDs |
|---|---|---|---|---|
| blank | blank | any | 1, 2, 3, 4, 5 | 1, 2, 3, 4, 5 |
| calculus i | blank | unreviewed | 2, 3, 5 | 2, 3, 5 |
| blank | CHAIN RULE | any | 1, 2 | 1, 2 |
| Calculus I | chain rule | reviewed | 1 | 1 |
| Psychology | Chain Rule | any | none | none |
| blank | rule | any | none | none |

No-result output was `No matching mistakes.` Blank or unknown status re-prompted with `Use any, reviewed, or unreviewed.`

### Storage Cases Exercised

- Missing, zero-byte and header-only logs start empty; read-only startup creates no file.
- LF-only and CRLF-only newline files are invalid headers.
- Wrong header, blank row, four/six fields, duplicate ID, invalid integer, out-of-range integer, blank text, invalid flag, empty trailing flag and invalid UTF-8 are rejected without modifying the file.
- Unicode, commas, quotes, long notes and LF/CRLF data survive storage and reload.
- Surrounding spaces are trimmed in memory; reading does not rewrite storage; the next successful change writes trimmed fields.
- Unordered loaded IDs display sorted; a new ID comes from the maximum, not the row count.
- Integer.MAX_VALUE blocks Add without overflow while List and Review still work.
- A nonexistent save parent is not created. Null lists, null entries and duplicate IDs fail validation before replacing an existing log.
- A destination changed to a nonempty directory after startup makes Add/Review fail. The active list and next ID remain unchanged. After restoring the destination, retry succeeds with the original ID.
- Temporary files are removed after ordinary success and the exercised replacement failure.

### Limits

The unsupported-filesystem AtomicMoveNotSupportedException fallback is implemented but was not forced in this environment. Power loss, concurrent writers and large-data performance were not tested and are not claimed. Windows filesystem behavior requires the owner's final Windows run.

## Recorded Reports

| Report | Scope | Result |
|---|---|---|
| [m3.json](results/m3.json) | Initial automated Add/List checks | 7 passed |
| [m4.json](results/m4.json) | Persistence and save-failure recovery | 31 passed |
| [m5.json](results/m5.json) | Persistent Review and previous checks | 35 passed |
| [m6.json](results/m6.json) | Summary and MVP regression | 38 passed |
| [mvp-fresh-clone.json](results/mvp-fresh-clone.json) | Fresh MVP clone before filtering | 38 passed |
| [feature-branch.json](results/feature-branch.json) | Filtering feature plus MVP | 56 passed |
| [merged-main.json](results/merged-main.json) | Merged software | 56 passed |
| [fresh-clone.json](results/fresh-clone.json) | Full suite in a separate completed-source clone | 56 passed |
| [fresh-clone-setup.json](results/fresh-clone-setup.json) | Timed local clone, documented compilation and first launch | Passed; under five minutes |

The fresh-clone check used the completed local Git repository. It did not clone a nonexistent public finished release: the new commits still need to be pushed to GitHub.

## Historical Owner Checks

### M2 on Windows

Observed in Xiao Zhou's screenshots before commit f6f4ee8:

- Compilation returned to the PowerShell prompt without errors.
- Add Calculus I / Chain Rule / Practice Q7 printed `Mistake added. ID: 1`.
- Blank Course printed `This field cannot be blank.` and prompted again.
- Add Psychology / Memory / Practice 1, Q5 printed `Mistake added. ID: 2`.
- Menu choice 9 printed `Invalid choice.` and returned to the menu.
- Menu choice 0 printed `Goodbye.` and exited.

### Draft M3 on Windows

Observed in the later screenshot:

- Empty List printed `No mistakes logged yet.`
- ID 1 showed Calculus I / Chain Rule / Practice 2 Q7 / Unreviewed.
- ID 2 showed Psychology / Memory / Practice 1 Q3 / Unreviewed.
- The menu returned after listing.

Those versions used in-memory storage and, for draft M3, separate output lines per field. The completed version saves changes, uses one logical output line per entry, and uses menu choice 6 for Exit. Historical observations are retained as historical observations, not results for the new binary.

## Release Checks

| Check | Status |
|---|---|
| Original MVP works before starting the feature branch | Passed |
| Filtering and MVP regression pass on feature/filter-mistakes | Passed |
| Feature merged with a visible merge commit | Completed |
| Full checks pass on merged main | Passed |
| Fresh local clone follows README compile/run path in under five minutes | Passed |
| Source/data ignore rules exclude class files and personal logs | Checked |
| Completed app and launcher verified on native Windows | Pending |
| Owner-created diagram and editable source included | Pending |
| Real 3–4 minute recording linked and accessible | Pending |
| Completed commits pushed and verified from public GitHub clone | Pending |
