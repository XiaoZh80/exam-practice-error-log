# Manual tests

> **Status: no tests run yet.** Every scenario is *untested* until it has been run and the actual output recorded. Do not mark anything Pass from expectations alone.

Scenario definitions (starting data, steps and expected results) are in PRD v1.2, Sections 9–10. Use a disposable working directory with no `errors.tsv` unless a scenario says otherwise.

## Platforms tested

| Platform / terminal | JDK version | Date | Notes |
|---|---|---|---|
| *none yet* | | | |

## Results

| ID | Scenario | Branch / build | Expected (summary) | Actual output | Result | Fixes |
|---|---|---|---|---|---|---|
| AC01 | Create and list the four-entry fixture | — | IDs 1–4 in order, all Unreviewed | — | Untested | — |
| AC02 | Summary and review | — | chain rule: 2, then 1 after reviewing ID 1; alphabetical tie order | — | Untested | — |
| AC03 | Restart and continued identity | — | Data persists; next Add is ID 5; repeat/unknown review changes nothing | — | Untested | — |
| AC04 | Filter after adding ID 5 | — | Expected ID sets from the PRD table; file bytes unchanged | — | Untested | — |
| AC05 | Summary for fully reviewed course | — | Psychology shows only emotion; empty after all reviewed | — | Untested | — |
| AC06 | Input and read-only edge cases | — | Readable messages, re-prompts, no crashes | — | Untested | — |
| AC07 | Storage and ID boundaries | — | Invalid files stop startup unchanged; failed save changes nothing | — | Untested | — |

## Release checks

| Check | Result |
|---|---|
| MVP regression on `feature/filter-mistakes` | Untested |
| Full run on merged `main` | Untested |
| Fresh-clone README check (under 5 minutes) | Untested |
