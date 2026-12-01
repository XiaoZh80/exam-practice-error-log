# \# Manual Tests

# 

# > \*\*Status: M2 checks completed; full acceptance scenarios remain untested.\*\* Results below record observed behavior. Mark a test as passing only after running it and checking its actual output.

# 

# Full scenario definitions, including starting data, steps and expected results, are in PRD v1.2, Sections 9–10. Use a disposable working directory with no errors.tsv unless a scenario says otherwise.

# 

# \## Platforms Tested

# 

# | Platform / Terminal | JDK Version | Date | Notes |

# |---|---|---|---|

# | Windows / PowerShell 5.1 | 26.0.1 | 2026-11-30 | Compiled with --release 17; M2 checks below passed. |

# 

# \## Full Acceptance Results

# 

# These scenarios cover features beyond M2 and have not been completed.

# 

# | ID | Scenario | Branch / Build | Expected Result Summary | Actual Output | Result | Fixes |

# |---|---|---|---|---|---|---|

# | AC01 | Create and list the four-entry fixture | — | IDs 1–4 in order, all Unreviewed | — | Untested | — |

# | AC02 | Summary and review | — | Chain rule count is 2, then 1 after reviewing ID 1; tied counts use alphabetical topic order | — | Untested | — |

# | AC03 | Restart and continued identity | — | Data persists; next Add is ID 5; repeated or unknown review changes nothing | — | Untested | — |

# | AC04 | Filter after adding ID 5 | — | Matching ID sets agree with the PRD; file bytes remain unchanged | — | Untested | — |

# | AC05 | Summary for fully reviewed course | — | Psychology initially shows only emotion; no unreviewed topics remain after all entries are reviewed | — | Untested | — |

# | AC06 | Input and read-only edge cases | — | Readable messages, appropriate re-prompts and no crashes; read-only actions do not rewrite storage | — | Untested | — |

# | AC07 | Storage and ID boundaries | — | Invalid files stop startup without changes; failed saves do not update memory or report success | — | Untested | — |

# 

# \## M2 — Menu and In-Memory Add Checks

# 

# Build: local M2 working version on main, before the M2 commit.

# 

# Environment: Windows PowerShell 5.1 with JDK 26.0.1.

# 

# \### Compilation

# 

# Command:

# 

# &#x20;   javac --release 17 -d out src/Main.java src/ErrorEntry.java

# 

# Actual result: returned to the PowerShell prompt without compiler errors.

# 

# Result: PASS.

# 

# \### Startup

# 

# Command:

# 

# &#x20;   java -cp out Main

# 

# Actual output:

# 

# &#x20;   Exam Practice Error Log

# &#x20;   Entries are kept in memory only for now.

# 

# &#x20;   1. Add a mistake

# &#x20;   0. Exit

# &#x20;   Choose an option:

# 

# Result: PASS.

# 

# \### Add the First Entry

# 

# Input:

# 

# &#x20;   Menu choice: 1

# &#x20;   Course: Calculus I

# &#x20;   Topic: Chain Rule

# &#x20;   Note: Practice Q7

# 

# Actual output:

# 

# &#x20;   Mistake added. ID: 1

# 

# The menu appeared again.

# 

# Result: PASS.

# 

# \### Reject a Blank Course and Add the Second Entry

# 

# Input:

# 

# &#x20;   Menu choice: 1

# &#x20;   Course: \[pressed Enter without typing]

# 

# Actual output:

# 

# &#x20;   This field cannot be blank.

# &#x20;   Course:

# 

# Then entered:

# 

# &#x20;   Course: Psychology

# &#x20;   Topic: Memory

# &#x20;   Note: Practice 1, Q5

# 

# Actual output:

# 

# &#x20;   Mistake added. ID: 2

# 

# The menu appeared again. The blank input did not consume an ID.

# 

# Result: PASS.

# 

# \### Reject an Invalid Menu Choice

# 

# Input:

# 

# &#x20;   Menu choice: 9

# 

# Actual output:

# 

# &#x20;   Invalid choice.

# 

# The menu appeared again.

# 

# Result: PASS.

# 

# \### Exit Normally

# 

# Input:

# 

# &#x20;   Menu choice: 0

# 

# Actual output:

# 

# &#x20;   Goodbye.

# 

# The application exited and returned to the PowerShell prompt.

# 

# Result: PASS.

# 

# \### Current Limitations

# 

# \- Entries currently exist only in memory and are lost when the application exits.

# \- File persistence is planned for M4.

# \- Listing, reviewing, topic summaries and filtering are not implemented yet.

# \- These checks do not establish that the full AC01–AC07 scenarios pass.

# \- Tab rejection, whitespace trimming, blank topic/note handling and end-of-input behavior have not yet been tested.

# 

# \## Release Checks

# 

# | Check | Result |

# |---|---|

# | MVP regression on feature/filter-mistakes | Untested |

# | Full acceptance run on merged main | Untested |

# | Fresh-clone README check, under five minutes with prerequisites installed | Untested |

