# Development Notes

The existing public history through `f6f4ee8` is preserved. Xiao Zhou set up the repository and tested the early Add and List workflow on Windows. The subsequent implementation commits were produced with an AI coding assistant during a single real development session, at their actual timestamps. They do not represent weeks of independent work, and no dates were fabricated.

## Changes from the early version

- Listing uses one logical output line per entry, matching the specified release format; the earlier interactive draft printed separate field lines.
- Add confirms `Saved entry N.` only after persistence succeeds. Earlier versions stored entries only in memory.
- The menu grew as features were implemented. The complete MVP used 5 for Exit; the filtering extension uses 5 for Filter and 6 for Exit. Zero is invalid in the release menu.
- Field validation is shared in ErrorEntry so keyboard input and stored rows follow the same rules. Scanner.nextLine already consumes keyboard line endings; shared validation also protects the storage API.
- Save paths are made absolute before finding their parent. This allows the ordinary bare path errors.tsv to work.
- Loaded surrounding spaces are accepted and trimmed in memory. Read-only actions preserve the original bytes and modification time.
- README, matrix and test documents had escaped Markdown and heading prefixes introduced while copying. Their Markdown was normalized without changing the agreed feature priorities.

## Limits of the evidence

Tests use fictional data in disposable directories. Failed saves are exercised by changing the destination to a nonempty directory after startup, then restoring it and retrying. This verifies that memory and IDs are not updated after the failure. Atomic-move fallback on an unsupported filesystem is implemented but not forced in these runs. Multi-process access, power failures, and large-data performance are outside the test claims.

The system diagram and demo recording are owner-created deliverables. They remain pending, and no generated diagram or synthetic walkthrough is provided.

## Feature branch verification

The runnable MVP was cloned separately and passed 38 regression checks in about five seconds. Filtering was then implemented on feature/filter-mistakes and passed 56 checks, covering the new feature and the original MVP. Read-only checks compare both file bytes and modification time. Full transcripts and source hashes are in tests/results/.
