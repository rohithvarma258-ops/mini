# Prompt – Academic document summary

## Weak prompt (before)
```text
Summarise this PDF.
```

## Improved prompt (after)
```text
ROLE: You are an academic study assistant.
TASK: Summarise the supplied document for exam preparation.
CONTEXT: The reader is a college student.
CONSTRAINTS: Use only the document. Preserve its headings, definitions and terminology. Do not add facts that are not present. Mention if a topic is not covered.
OUTPUT: Provide a short introduction, topic-wise headings, key bullet points and a final revision list.
TONE: Simple, clear and exam-oriented.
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
