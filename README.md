# Smallest Log Timing Extractor

Reads the single file in `/input/<id>.in`, sums every integer matched by `took=(\d+)ms`, and writes the total (no newline) to `/output/<id>.out`.

## Run

```bash
python3 main.py        # grader-style run (expects /input and /output)
python3 test_smallest.py  # self-test using temp dirs
```
