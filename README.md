# Git Diff Hygiene

Check a unified patch file for trailing whitespace on added lines and unresolved conflict markers. This standalone checker does not modify the patch or repository.

```powershell
python git_diff_hygiene.py change.patch
```

Requires Python 3.10+ and the standard library only. Exit status is 0 when the patch passes, 1 when issues are found, and 2 when the file cannot be read.

Run tests with `python -m unittest discover -s tests -v`.
