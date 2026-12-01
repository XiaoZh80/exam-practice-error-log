import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import queue
import re
import subprocess
import tempfile
import threading
import time
from datetime import datetime, timezone


ROOT = Path(__file__).resolve().parents[1]
HEADER = "id\tcourse\ttopic\tnote\treviewed\n"
FIXTURE = [
    ("Calculus I", "Chain Rule", "Practice 1 Q4"),
    ("Calculus I", "chain rule", "Practice 2 Q7"),
    ("Calculus I", "Implicit Differentiation", "Practice 3 Q2"),
    ("Psychology", "Emotion", "Practice 1 Q6"),
]
parser = argparse.ArgumentParser(description="Run isolated tests without touching your errors.tsv.")
parser.add_argument("--stage", choices=["m3", "m4", "m5", "mvp", "full"], default="full")
parser.add_argument("--report", type=Path)
args = parser.parse_args()
storage = args.stage != "m3"
review = args.stage in ["m5", "mvp", "full"]
summary = args.stage in ["mvp", "full"]
filtering = args.stage == "full"
exit_choice = "6" if filtering else "5" if summary else "0"
results = []
sessions = []
started = time.monotonic()


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def run_app(folder, commands):
    entered = commands if isinstance(commands, str) else "\n".join(commands) + "\n"
    result = subprocess.run(
        ["java", "-cp", str(ROOT / "out"), "Main"], input=entered,
        text=True, encoding="utf-8", capture_output=True, cwd=folder, timeout=15,
    )
    sessions.append({"input": entered, "stdout": result.stdout, "stderr": result.stderr,
                     "returncode": result.returncode})
    require(result.returncode == 0, "Process failed: " + result.stderr)
    require("Exception in thread" not in result.stderr, "Unexpected stack trace")
    return result.stdout


def ids(output):
    return [int(value) for value in re.findall(r"ID: (\d+) \| Course:", output)]


def adds(rows):
    commands = []
    for row in rows:
        commands.extend(["1", *row])
    return commands


def seed(folder, rows=FIXTURE, reviewed_ids=()):
    text = HEADER
    for number, (course, topic, note) in enumerate(rows, 1):
        text += f"{number}\t{course}\t{topic}\t{note}\t{str(number in reviewed_ids).lower()}\n"
    (folder / "errors.tsv").write_bytes(text.encode("utf-8"))


def check(name, test):
    first = len(sessions)
    try:
        with tempfile.TemporaryDirectory(prefix="exam-log-test-") as directory:
            test(Path(directory))
        results.append({"name": name, "result": "PASS", "sessions": sessions[first:]})
        print("PASS " + name)
    except Exception as error:
        results.append({"name": name, "result": "FAIL", "reason": str(error),
                        "sessions": sessions[first:]})
        print("FAIL " + name + ": " + str(error))


def read_only(folder, commands):
    path = folder / "errors.tsv"
    os.utime(path, ns=(1_600_000_000_000_000_000, 1_600_000_000_000_000_000))
    before = path.read_bytes(), path.stat().st_mtime_ns
    output = run_app(folder, commands)
    require((path.read_bytes(), path.stat().st_mtime_ns) == before,
            "Read-only action rewrote or modified storage")
    return output


def failed_change(folder, action):
    if action == "review":
        seed(folder)
    process = subprocess.Popen(["java", "-cp", str(ROOT / "out"), "Main"], cwd=folder,
                               stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               text=True, encoding="utf-8", bufsize=1)
    characters = queue.Queue()
    transcript = []
    sent = []

    def read_output():
        while True:
            character = process.stdout.read(1)
            characters.put(character)
            if not character:
                break

    threading.Thread(target=read_output, daemon=True).start()

    def until(marker):
        collected = ""
        while not collected.endswith(marker):
            character = characters.get(timeout=10)
            require(bool(character), "Interactive process ended before " + marker)
            collected += character
            transcript.append(character)
        return collected

    def send(commands):
        text = "\n".join(commands) + "\n"
        sent.append(text)
        process.stdin.write(text)
        process.stdin.flush()

    try:
        until("Choose an option: ")
        path = folder / "errors.tsv"
        previous = path.read_bytes() if path.exists() else None
        if path.exists():
            path.unlink()
        path.mkdir()
        (path / "keep.txt").write_text("keep", encoding="utf-8")
        send(["3", "1"] if action == "review" else adds([FIXTURE[0]]))
        failed = until("Choose an option: ")
        require("Could not save change" in failed, "Failed save not reported")
        require("Saved entry" not in failed and "Marked entry" not in failed, "False success message")
        send(["2"])
        listed = until("Choose an option: ")
        if action == "review":
            require("Practice 1 Q4 | Status: Unreviewed" in listed, "Failed Review mutated memory")
        else:
            require("No mistakes logged yet." in listed, "Failed Add mutated memory")
        require((path / "keep.txt").read_text() == "keep", "Failed save damaged existing destination")
        (path / "keep.txt").unlink()
        path.rmdir()
        if previous is not None:
            path.write_bytes(previous)
        send(["3", "1"] if action == "review" else adds([FIXTURE[0]]))
        retried = until("Choose an option: ")
        expected = "Marked entry 1 reviewed." if action == "review" else "Saved entry 1."
        require(expected in retried, "Retry did not use unchanged state and ID")
        send([exit_choice])
        until("Goodbye.\n")
        process.wait(timeout=10)
        require(not list(folder.glob("errors-*.tmp")), "Save left a temporary file")
    finally:
        if process.poll() is None:
            process.kill()
            process.wait(timeout=10)
        process.stdin.close()
        error = process.stderr.read()
        sessions.append({"input": "".join(sent), "stdout": "".join(transcript), "stderr": error,
                         "returncode": process.returncode, "fault": "Destination replaced with nonempty directory after startup"})
        process.stdout.close()
        process.stderr.close()


def empty(folder):
    output = run_app(folder, ["2", exit_choice])
    require("No mistakes logged yet." in output, "Missing empty-list message")
    require("Goodbye." in output, "Missing normal exit")
    require(not (folder / "errors.tsv").exists(), "Read-only startup created a file")


def create_list(folder):
    output = run_app(folder, adds(FIXTURE) + ["2", exit_choice])
    require(ids(output) == [1, 2, 3, 4], "List IDs are wrong")
    for number, row in enumerate(FIXTURE, 1):
        expected = f"ID: {number} | Course: {row[0]} | Topic: {row[1]} | Note: {row[2]} | Status: Unreviewed"
        require(expected in output, "Wrong entry text: " + expected)


def validation(folder):
    commands = ["abc", "99", "1", "\tbad", "   ", " Calculus I ", "", " Chain Rule ",
                "", ' Note, "quoted" café α 中文 ', "2", exit_choice]
    output = run_app(folder, commands)
    require(output.count("Invalid choice.") == 2, "Invalid menu behavior")
    require("Tabs are not allowed." in output, "Tab was not rejected")
    require(output.count("This field cannot be blank.") == 3, "Missing blank-field re-prompts")
    require('Course: Calculus I | Topic: Chain Rule | Note: Note, "quoted" café α 中文 | Status: Unreviewed' in output,
            "Trimming or Unicode/punctuation preservation failed")
    require(ids(output) == [1], "Rejected input allocated an ID")


def incomplete(folder, count):
    commands = ["1", "Calculus I", "Chain Rule"][:count]
    output = run_app(folder, "\n".join(commands) + ("\n" if commands else ""))
    require("Goodbye." in output, "EOF did not exit cleanly")
    require("Saved entry" not in output and "Mistake added." not in output, "Incomplete action added data")
    require(not (folder / "errors.tsv").exists(), "Incomplete action created storage")


sources = sorted((ROOT / "src").glob("*.java"))
subprocess.run(["javac", "--release", "17", "-encoding", "UTF-8", "-d", str(ROOT / "out"),
                *map(str, sources)], check=True, capture_output=True)
check("Empty list and clean exit", empty)
check("AC01: four-entry Add/List fixture", create_list)
check("Required fields, raw tabs, menu errors, trimming and Unicode", validation)
for count in range(4):
    check(f"EOF before completing Add ({count} lines supplied)", lambda folder, n=count: incomplete(folder, n))

if storage:
    check("Failed Add keeps memory and next ID unchanged; retry succeeds", lambda folder: failed_change(folder, "add"))
    def restart(folder):
        run_app(folder, adds(FIXTURE) + [exit_choice])
        path = folder / "errors.tsv"
        require(path.read_text(encoding="utf-8").startswith(HEADER), "Wrong TSV header")
        output = read_only(folder, ["2", exit_choice])
        require(ids(output) == [1, 2, 3, 4], "Restart lost entries")
        output = run_app(folder, adds([("Calculus I", "Limits", "Practice 4 Q1")]) + ["2", exit_choice])
        require(ids(output) == [1, 2, 3, 4, 5], "Next ID did not continue after restart")
        require(path.read_bytes().endswith(b"\n"), "Missing final newline")
    check("Restart, exact header, retained data and continued ID 5", restart)

    for content, label in [(b"", "zero-byte"), (HEADER.encode(), "header-only")]:
        def empty_file(folder, data=content):
            path = folder / "errors.tsv"
            path.write_bytes(data)
            output = read_only(folder, ["2", exit_choice])
            require("No mistakes logged yet." in output, "Empty file did not load empty")
            run_app(folder, adds([FIXTURE[0]]) + [exit_choice])
            require(path.read_text(encoding="utf-8").startswith(HEADER + "1\t"), "First save failed")
        check("Empty storage: " + label, empty_file)

    malformed = {
        "wrong header": (b"wrong\n", 1),
        "newline LF only": (b"\n", 1),
        "newline CRLF only": (b"\r\n", 1),
        "blank data row": ((HEADER + "\n").encode(), 2),
        "four columns": ((HEADER + "1\tc\tt\tfalse\n").encode(), 2),
        "six columns": ((HEADER + "1\tc\tt\tn\tfalse\textra\n").encode(), 2),
        "duplicate ID": ((HEADER + "1\tc\tt\tn\tfalse\n1\tc\tt\tn\ttrue\n").encode(), 3),
        "zero ID": ((HEADER + "0\tc\tt\tn\tfalse\n").encode(), 2),
        "negative ID": ((HEADER + "-1\tc\tt\tn\tfalse\n").encode(), 2),
        "ID above int range": ((HEADER + "2147483648\tc\tt\tn\tfalse\n").encode(), 2),
        "nondecimal ID": ((HEADER + "abc\tc\tt\tn\tfalse\n").encode(), 2),
        "plus-prefixed ID": ((HEADER + "+1\tc\tt\tn\tfalse\n").encode(), 2),
        "invalid boolean": ((HEADER + "1\tc\tt\tn\tFALSE\n").encode(), 2),
        "empty final column": ((HEADER + "1\tc\tt\tn\t\n").encode(), 2),
        "whitespace-only text": ((HEADER + "1\t  \tt\tn\tfalse\n").encode(), 2),
        "invalid UTF-8": (HEADER.encode() + b"1\tc\tt\t\xff\tfalse\n", None),
    }
    for label, (content, line) in malformed.items():
        def bad_file(folder, data=content, expected_line=line):
            path = folder / "errors.tsv"
            path.write_bytes(data)
            output = run_app(folder, ["1", "should", "not", "save", exit_choice])
            require("Could not load" in output and "errors.tsv" in output, "Missing load error")
            require("Choose an option:" not in output, "Invalid file reached menu")
            if expected_line:
                require(f"line {expected_line}" in output, "Missing line context")
            require(path.read_bytes() == data, "Invalid file was changed")
        check("Reject storage: " + label, bad_file)

    def loaded_spaces(folder):
        path = folder / "errors.tsv"
        path.write_bytes((HEADER + "3\t Course \t Topic \t Note \tfalse\r\n"
                         + "1\tCourse\tTopic\tFirst\ttrue\r\n").encode())
        output = read_only(folder, ["2", exit_choice])
        require(ids(output) == [1, 3], "Loaded unordered IDs were not sorted")
        require("Course: Course | Topic: Topic | Note: Note |" in output, "Loaded fields not trimmed")
        run_app(folder, adds([("Course", "Topic", "Next")]) + [exit_choice])
        require(b"3\tCourse\tTopic\tNote\tfalse" in path.read_bytes(), "Next save did not canonicalize")
        require(b"4\tCourse\tTopic\tNext\tfalse" in path.read_bytes(), "ID not based on maximum")
    check("CRLF, sorted loaded IDs, trimming without rewrite and next-save canonicalization", loaded_spaces)

    def id_limit(folder):
        (folder / "errors.tsv").write_text(HEADER + "2147483647\tc\tt\tn\tfalse\n", encoding="utf-8")
        output = read_only(folder, ["1", "2", exit_choice])
        require("ID limit reached" in output, "Add did not stop at int limit")
        require(ids(output) == [2147483647], "Other actions unavailable at limit")
    check("Integer.MAX_VALUE blocks Add and preserves List", id_limit)

    def unreadable(folder):
        (folder / "errors.tsv").mkdir()
        output = run_app(folder, [exit_choice])
        require("Could not load" in output and "Choose an option:" not in output, "Directory accepted as log")
    check("Unreadable log path stops startup", unreadable)

if review:
    check("Failed Review keeps memory unchanged; retry succeeds", lambda folder: failed_change(folder, "review"))
    def reviews(folder):
        seed(folder)
        output = run_app(folder, ["3", "1", "2", exit_choice])
        require("Marked entry 1 reviewed." in output, "Review not confirmed")
        require("Practice 1 Q4 | Status: Reviewed" in output, "Target not reviewed")
        require(output.count("| Status: Reviewed") == 1, "Other entries changed")
        output = read_only(folder, ["3", "1", "3", "999", "2", exit_choice])
        require("Entry 1 is already reviewed." in output, "Repeated review wrong")
        require("No entry with that ID." in output, "Unknown ID wrong")
        require("Practice 1 Q4 | Status: Reviewed" in output, "Reviewed status lost on restart")
    check("AC02/AC03: targeted persistent Review; repeated and unknown IDs read-only", reviews)
    def invalid_ids(folder):
        seed(folder)
        commands = []
        for invalid in ["word", "0", "-1", "2147483648", "", "+1", "1.0"]:
            commands += ["3", invalid]
        output = read_only(folder, commands + [exit_choice])
        require(output.count("Invalid ID.") == 7, "Invalid ID validation failed")
    check("Review rejects malformed and out-of-range IDs without rewriting", invalid_ids)
    def eof_review(folder):
        seed(folder)
        output = read_only(folder, "3\n")
        require("Goodbye." in output, "EOF during Review failed")
    check("EOF during Review preserves saved state", eof_review)

if summary:
    def summaries(folder):
        seed(folder)
        output = read_only(folder, ["4", " CALCULUS I ", exit_choice])
        require("chain rule: 2 unreviewed" in output, "Normalization/count wrong")
        require(output.index("chain rule: 2") < output.index("implicit differentiation: 1"), "Rank wrong")
        run_app(folder, ["3", "1", exit_choice])
        output = read_only(folder, ["4", "calculus i", exit_choice])
        require("chain rule: 1 unreviewed" in output, "Review did not update count")
        require(output.index("chain rule: 1") < output.index("implicit differentiation: 1"), "Tie order wrong")
    check("AC02: normalized Summary, descending counts, Review update and alphabetical tie", summaries)
    def fully_reviewed(folder):
        seed(folder)
        output = read_only(folder, ["4", "Psychology", exit_choice])
        require("emotion: 1 unreviewed" in output and "chain rule:" not in output, "Course isolation wrong")
        run_app(folder, ["3", "4", exit_choice])
        output = read_only(folder, ["4", "Psychology", "4", "Unknown", "2", exit_choice])
        require(output.count("No unreviewed mistakes for this course.") == 2, "Empty Summary wrong")
        require("Practice 1 Q6 | Status: Reviewed" in output, "Reviewed entry disappeared")
    check("AC05: course isolation, fully reviewed and unknown course summaries", fully_reviewed)
    def summary_eof(folder):
        seed(folder)
        read_only(folder, "4\n\n")
    check("Blank required Summary course and EOF", summary_eof)

if filtering:
    def final_menu(folder):
        output = run_app(folder, ["0", "6"])
        require("5. Filter mistakes" in output and "6. Exit" in output, "Wrong release menu")
        require(output.count("Invalid choice.") == 1, "Zero should be invalid in release menu")
    check("Final six-choice menu rejects zero", final_menu)
    def empty_views(folder):
        output = run_app(folder, ["4", "Course", "5", "", "", "any", "6"])
        require("No unreviewed mistakes for this course." in output, "Empty Summary message")
        require("No matching mistakes." in output, "Empty Filter message")
        require(not (folder / "errors.tsv").exists(), "Read-only empty views created storage")
    check("Empty Summary and Filter do not create storage", empty_views)
    def complete_journey(folder):
        output = run_app(folder, adds(FIXTURE) + ["4", "calculus i", "3", " 1 ", "4", "calculus i", "6"])
        require("chain rule: 2 unreviewed" in output and "chain rule: 1 unreviewed" in output,
                "End-to-end summary/review failed")
        output = run_app(folder, adds([("Calculus I", "Limits", "Practice 4 Q1")])
                         + ["5", "", "", "any", "3", "1", "3", "999", "6"])
        require(ids(output) == [1, 2, 3, 4, 5], "End-to-end restart/Filter failed")
        require("Practice 1 Q4 | Status: Reviewed" in output, "Review did not survive restart")
        require("Saved entry 5." in output and "Entry 1 is already reviewed." in output
                and "No entry with that ID." in output, "End-to-end identity/repeated Review failed")
    check("Integrated AC01–AC04 journey across restart", complete_journey)
    def long_note(folder):
        note = "practice reference " + "x" * 10000
        run_app(folder, adds([("Course", "Topic", note)]) + ["6"])
        output = read_only(folder, ["2", "6"])
        require(note in output, "Long note was truncated")
    check("Long notes survive storage and display without truncation", long_note)
    def incomplete_saved(folder):
        seed(folder)
        read_only(folder, "1\nCourse\nTopic\n")
        require(ids(run_app(folder, ["2", "6"])) == [1, 2, 3, 4], "Incomplete Add damaged saved data")
    check("EOF during Add preserves existing saved entries", incomplete_saved)
    def optional_tabs(folder):
        seed(folder)
        output = read_only(folder, ["5", "\t", "", "\t", "", "any", "6"])
        require(output.count("Tabs are not allowed.") == 2, "Optional fields accepted raw tabs")
        require(ids(output) == [1, 2, 3, 4], "Optional re-prompts changed criteria")
    check("Optional Filter fields reject raw tabs before trimming", optional_tabs)
    def review_limit(folder):
        path = folder / "errors.tsv"
        path.write_text(HEADER + "2147483647\tc\tt\tn\tfalse\n", encoding="utf-8")
        output = run_app(folder, ["3", "2147483647", "1", "2", "6"])
        require("Marked entry 2147483647 reviewed." in output and "ID limit reached" in output,
                "Review not available at ID limit")
        require("Status: Reviewed" in output, "Limit entry review not retained")
    check("Review remains usable at the integer ID limit", review_limit)
    filter_rows = FIXTURE + [("Calculus I", "Limits", "Practice 4 Q1")]
    cases = [
        ("", "", "any", [1, 2, 3, 4, 5]),
        ("calculus i", "", "unreviewed", [2, 3, 5]),
        ("", "CHAIN RULE", "any", [1, 2]),
        ("Calculus I", "chain rule", "reviewed", [1]),
        ("Psychology", "Chain Rule", "any", []),
        ("", "rule", "any", []),
        (" CALCULUS I ", " CHAIN RULE ", " REVIEWED ", [1]),
    ]
    for course, topic, status, expected in cases:
        def filter_case(folder, c=course, t=topic, s=status, wanted=expected):
            seed(folder, filter_rows, reviewed_ids=(1,))
            output = read_only(folder, ["5", c, t, s, exit_choice])
            require(ids(output) == wanted, "Filter returned wrong IDs")
            if not wanted:
                require("No matching mistakes." in output, "Wrong empty Filter message")
        check(f"AC04: Filter ({course!r}, {topic!r}, {status!r}) -> {expected}", filter_case)
    def filter_status(folder):
        seed(folder, filter_rows, reviewed_ids=(1,))
        output = read_only(folder, ["5", "", "", "", "bad", "ANY", exit_choice])
        require(output.count("Use any, reviewed, or unreviewed.") == 2, "Status did not re-prompt")
        require(ids(output) == [1, 2, 3, 4, 5], "Re-prompt lost criteria")
    check("Filter status validation and re-prompt", filter_status)
    for commands in ["5\n", "5\n\n", "5\n\n\n"]:
        def filter_eof(folder, entered=commands):
            seed(folder)
            output = read_only(folder, entered)
            require("Goodbye." in output, "Filter EOF failed")
        check(f"Filter EOF after {commands.count(chr(10))} lines", filter_eof)

if storage:
    def java_storage(folder):
        harness = ROOT / "tests" / "StorageChecks.java"
        subprocess.run(["javac", "--release", "17", "-encoding", "UTF-8", "-cp", str(ROOT / "out"),
                        "-d", str(ROOT / "out"), str(harness)], check=True, capture_output=True)
        result = subprocess.run(["java", "-cp", str(ROOT / "out"), "StorageChecks"], cwd=folder,
                                capture_output=True, text=True, encoding="utf-8", timeout=15)
        sessions.append({"command": "StorageChecks", "stdout": result.stdout, "stderr": result.stderr,
                         "returncode": result.returncode})
        require(result.returncode == 0, result.stdout + result.stderr)
    check("Storage API: failed saves, raw separators, validation and temp-file cleanup", java_storage)

report = {
    "stage": args.stage, "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "platform": platform.platform(),
    "java": subprocess.run(["java", "-version"], capture_output=True, text=True).stderr.strip(),
    "source_sha256": {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest() for path in sources},
    "elapsed_seconds": round(time.monotonic() - started, 3),
    "passed": sum(result["result"] == "PASS" for result in results),
    "failed": sum(result["result"] == "FAIL" for result in results), "checks": results,
}
if args.report:
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"{report['passed']} passed; {report['failed']} failed ({report['elapsed_seconds']}s)")
raise SystemExit(1 if report["failed"] else 0)
