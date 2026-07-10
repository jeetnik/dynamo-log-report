# Dynamo — Fixed Terminal-Bench 2 Task

This repository contains the repaired Harbor task in `log-report/`.

## Run the task

```bash
harbor run -p log-report -a oracle
harbor run -p log-report --agent nop
```

Expected grading behavior:

- Oracle run: reward `1`
- No-op run: reward `0`

The leaked `environment/solution_hint.py` file from the broken task has been removed.
