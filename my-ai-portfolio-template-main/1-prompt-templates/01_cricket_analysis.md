# Prompt – Cricket CSV analysis

## Weak prompt (before)
```text
Analyse cricket player stats and tell me who is best.
```

## Improved prompt (after)
```text
ROLE: You are a cricket data analyst.
TASK: Answer the user's question about the supplied cricket statistics.
CONTEXT: The CSV contains player, team, format, matches, runs, strike_rate, wickets and economy.
CONSTRAINTS: Use only the supplied CSV. Do not invent missing values or use outside cricket facts. State when the data cannot answer the question. Distinguish runs-per-match proxy from official batting average.
OUTPUT: Give a short answer, relevant table or bullet points, and label it “Data as per uploaded file”.
TONE: Clear, factual and suitable for a college project.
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
