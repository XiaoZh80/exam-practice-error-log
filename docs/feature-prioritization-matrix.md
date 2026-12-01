# \# Feature-Prioritization Matrix

# 

# > \*\*Status: reviewed and approved by Xiao Zhou.\*\* Based on PRD v1.2.

# 

# This matrix separates the features needed for the MVP from later improvements, tasks handled by Java's standard library, and ideas excluded from this release.

# 

# \*\*Value\*\* describes how much a feature helps someone record mistakes and decide what to study next. \*\*Effort\*\* estimates the work needed to implement it. \*\*Stage\*\* identifies its planned milestone.

# 

# \## Do — MVP

# 

# \*\*Important and urgent:\*\* these features are needed for the first working version. Complete and test them before starting filtering.

# 

# | Feature | Value | Effort | Stage | Reason |

# |---|---|---|---|---|

# | Terminal menu | High | Low | M2 | Gives users a clear way to reach each action and exit. |

# | Add a mistake | High | Low | M2 | Records a course, topic and note with a unique ID and an initial Unreviewed status. |

# | List mistakes with status | High | Low | M3 | Shows saved entries so users can find and revisit their mistakes. |

# | Save and load errors.tsv | High | High | M4 | Keeps entries between sessions and validates stored data before using it. |

# | Mark a mistake reviewed | High | Medium | M5 | Separates reviewed entries from outstanding ones while keeping their notes. |

# | Topic summary by course | High | Medium | M6 | Ranks topics by their number of unreviewed entries to help users choose what to study. |

# | Shared input validation | Medium | Low | M2–M7 | Handles blank fields, invalid choices and invalid IDs without crashing. |

# 

# \## Schedule — Planned Improvements

# 

# \*\*Important but not urgent:\*\* these features come after the MVP works. Filtering is the planned enhancement required for App v1.0; the other two are future possibilities.

# 

# | Feature | Value | Effort | Stage | Reason |

# |---|---|---|---|---|

# | Filter by course, topic and review status | High | Medium | F1, App v1.0 | Shows a focused list of matching entries, including their notes. Build on feature/filter-mistakes and merge after feature checks and MVP regression checks pass. |

# | Dates on entries with weekly summaries | Medium | High | Future | Helps users track activity over time, but requires a storage-format update and a plan for existing files. |

# | Edit saved entry text | Medium | Medium | Future | Lets users correct typos, but adds another action that changes data and needs reliable saving. |

# 

# \## Delegate — Java Standard-Library Functions

# 

# \*\*Urgent supporting work, but not custom product features:\*\* use existing Java tools for these tasks instead of writing replacements. These tasks still need correct integration and testing.

# 

# | Need | Standard-library tools | Used in |

# |---|---|---|

# | Read keyboard input and detect end of input | Scanner.nextLine(), Scanner.hasNextLine() | Menu and prompts |

# | Trim text and normalize comparisons | String.trim(), String.toLowerCase(Locale.ROOT) | Validation, Summary and Filter |

# | Parse numeric IDs | Integer.parseInt(), Long.parseLong(), NumberFormatException | Review and loading |

# | Split TSV rows while preserving empty fields | String.split("\\\\t", -1) | Loading |

# | Read and write UTF-8 files | Files.readAllLines(), Files.newBufferedWriter(), StandardCharsets.UTF\_8 | Storage |

# | Resolve the save directory | Path.toAbsolutePath().normalize().getParent() | Saving |

# | Create a temporary file and replace the saved file | Files.createTempFile(), Files.move() | Saving |

# | Count and rank topics | HashMap, List.sort(), Comparator | Summary |

# 

# Saving will follow the PRD's temporary-file and replacement procedure, including its fallback when atomic moves are unsupported. Using library functions does not remove the need to handle errors.

# 

# \## Delete — Excluded Ideas

# 

# \*\*Neither important nor urgent for this release:\*\* these ideas add work without being necessary for the intended workflow.

# 

# | Idea | Reason for excluding it |

# |---|---|

# | Automatic grading of answers | The app records mistakes users have already identified. Checking answers would be a separate feature with a much larger scope. |

# | Importing from websites or course platforms | Adds network access and platform-specific parsing to an app designed to work offline. |

# | Accounts and cloud sync | A local log does not need accounts, hosting or synchronization. |

# | Graphical user interface | A terminal supports the planned workflow and keeps the implementation manageable. |

# | Database | A small local TSV file is sufficient for the expected data. |

# | Deleting entries | Keeping entries preserves their history and avoids adding deletion and recovery rules. |

# | Undo-review | Review is one-way in App v1.0, which keeps the status rules simple. |

