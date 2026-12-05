# JSONL Inspect

Validate a JSON Lines file and count how many records contain each top-level
field. Useful for checking data exports before importing them into another tool.

Requires Python 3.8 or later. No third-party dependencies.

```sh
python3 jsonl_inspect.py records.jsonl
printf '%s\n' '{"id":1}' '{"id":2,"active":true}' | python3 jsonl_inspect.py -
```

The example prints:

```json
{"fields": {"active": 1, "id": 2}, "invalid": 0, "valid": 2}
```

Invalid records are reported with their line number on standard error. Blank
lines are invalid. Arrays, scalars and null count as valid JSON records and
add no fields. The exit code is 0 for valid input, 1 for invalid records, and 2
if the input cannot be read.
