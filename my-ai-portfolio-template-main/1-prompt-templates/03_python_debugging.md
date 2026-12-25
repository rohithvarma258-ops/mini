# Prompt – Python code debugging

## Weak prompt (before)
```text
Fix my Python code.
```

## Improved prompt (after)
```text
ROLE: You are a Python debugging assistant.
TASK: Diagnose the error in the code and propose a minimal correction.
CONTEXT: The code is a beginner-level college project.
CONSTRAINTS: Identify the exact faulty statement, explain the cause, preserve unrelated code, and do not claim the fix works without a test.
OUTPUT: Show the error, cause, corrected code, test input and expected output.
TONE: Beginner-friendly and precise.
```

## Why the improved prompt is stronger
It defines the role, task, context, constraints and expected output. It also tells the model what information it may use and how to handle missing information.

## Scores (1–5)
These are **initial self-assessment scores**, not independently measured benchmark results. Re-test with your chosen tools and update them.

| Criterion | Weak | Improved |
|---|---:|---:|
| Relevance | 2 | 5 |
| Format | 1 | 5 |
| Tone | 3 | 5 |
| Accuracy constraints | 1 | 5 |
