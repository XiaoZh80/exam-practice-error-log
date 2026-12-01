# Owner Release Checklist

The software can be run and tested now. These remaining tasks require Xiao Zhou's own actions and must not be marked complete before they happen.

## 1. Run the completed app on Windows

Use a separate extracted project folder to keep the earlier working copy intact. From PowerShell in the completed folder:

```powershell
javac --release 17 -encoding UTF-8 -d out src/Main.java src/ErrorEntry.java src/ErrorStorage.java
java -cp out Main
```

Try Add, List, Review, Summary and Filter, then choose 6 to exit. Restart and confirm entries and statuses remain. Optionally run `python tests/run_tests.py` if Python 3.9+ is installed. Record the actual Windows results; the Linux run is not evidence of Windows execution.

## 2. Draw the system diagram yourself

Use a diagramming tool. Show the entry point, each major operation, the local file and labeled data/control flows. Include filtering and the save-success/failure behavior. Export `docs/system-diagram.png` and keep the editable source next to it. Check that someone unfamiliar with the code can understand the diagram, then embed the image in the root README and update the roadmap and docs index.

## 3. Record the walkthrough

Aim for 3–4 minutes. Use fictional data and your own explanation. This is a suggested time budget, not a claim that a recording exists:

- 0:00–0:25: Explain the problem and the app's scope.
- 0:25–1:20: Demonstrate Add, List, Summary and Review. Explain that reviewed means revisited, not mastered.
- 1:20–1:50: Demonstrate Filter, exit and restart to show persistence.
- 1:50–2:50: Explain the three Java files. Trace a successful Add through validation, proposed state, saving, and adopting the change. Explain why a failed save must not consume an ID.
- 2:50–3:30: Show the real commit history and filtering branch merge. Explain a real design change, such as one-line entry output, exact filter matching, or validating the complete saved file before showing the menu.
- 3:30–3:45: Mention the one-instance assumption, limitations and future plans.

Read and trace every method before recording. Describe AI assistance accurately; the later implementation commits were produced in one assistant session. Do not present their timestamps as weeks of independent development.

Upload the real recording somewhere accessible, add its link under Demo, and verify the link while signed out.

## 4. Publish and verify

The downloaded project includes its Git metadata and the original history, with main ahead of the previously published version. No force-push is needed. From the completed project folder:

```powershell
git status
git log --oneline --graph --all
git remote -v
git push origin main
git push origin feature/filter-mistakes
```

The remote should be `https://github.com/XiaoZh80/exam-practice-error-log.git`. If GitHub reports that the remote has new work, stop and inspect it instead of force-pushing.

After adding your own diagram and recording link, commit those real changes and push again. Then open a fresh terminal and clone from GitHub into another folder. Follow only the README, time setup with prerequisites installed, and record what actually works. The packaged tests cover fresh local clones; public GitHub release verification remains pending until the final push.
