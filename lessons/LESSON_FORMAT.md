# Lesson format

Every week's lesson file follows the same layout, so each day feels familiar. Week 1 (`week-01-pokedex.md`) is the reference.

## Each day

```markdown
## Day N · <Place>: <Title>

**Skills:** <comma separated list>

### Main challenge (100 XP)

1. Numbered steps. Name the function for the day (`day_N(...)`) and any helpers.
2. ...
N. Commit with the message `Day N: <title>` and push it.

**Sample output:**

<a code block of what a correct run prints, built from the real data files>

**Hints if you're stuck:**

<details><summary>Hint 1 · <topic></summary>

A gentle nudge: which idea or tool to reach for.

</details>

<details><summary>Hint 2 · <topic></summary>

More specific: how that tool works, shown on different data.

</details>

<details><summary>Hint 3 · <topic></summary>

Nearly there: the last piece of the puzzle, still not the answer.

</details>

### ✨ Shiny bonus (+50 XP)

Same three parts: numbered steps, sample output, collapsible hints.
```

## Rules

- **Sample output uses real data.** Generate it by running a reference solution against the data files, never by guessing numbers.
- **Hints nudge, they don't solve.** No hint should contain code that can be pasted in as the answer. Show techniques on other values (`"ab" * 3`), point to built-ins by what they do, and ask questions.
- **Hints go from gentle to specific**, usually three per challenge.
- **Day 7 is the Gym Battle** (300 XP plus the week's badge) and follows the same layout.
- Keep the blank line after each `<summary>` line and before `</details>` so GitHub renders the Markdown inside.
