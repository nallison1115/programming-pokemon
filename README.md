# programming-pokemon

Learning Python by building a text-based Pokemon battle simulator, one daily challenge at a time.
All examples use Gen 3 (Hoenn) and Gen 4 (Sinnoh) Pokemon.

## The journey

| Week | Badge | What you build | Python skills |
|------|-------|----------------|---------------|
| 1 | 🔍 Pokedex Badge | Command line Pokedex lookup | dicts, lists, loops, functions, JSON files, Git |
| 2 | ⚔️ Move Badge | `Pokemon` and `Move` classes, type chart, damage formula | classes, methods, modules, pytest |
| 3 | 🥊 Duel Badge | Turn-based 1v1 battle in the terminal | game loops, randomness, input validation |
| 4 | 🏆 League Badge | 6v6 battles with switching and an AI opponent | program structure, simple AI, refactoring |
| 5+ | ✨ Bonus | Status effects, held items, saved teams, PokeAPI | whatever you want to learn next |

Each week's work becomes part of the final simulator, so nothing is throwaway.

## How the game works

- **Daily Route (about 2 hours).** One challenge per day in `lessons/`. Finish the main task to earn **100 XP**.
- **✨ Shiny bonus.** Every day has an optional harder bonus worth **+50 XP**.
- **🏟️ Gym Battle.** Day 7 of each week is a bigger challenge that ties the week together. Beat it to earn the week's **badge** and **300 XP**.
- **Trainer level.** Every 500 XP is one level. Track it all in [TRAINER_CARD.md](TRAINER_CARD.md).
- **Streaks.** Each day in a row you finish a route adds a 🔥 to your streak. No penalty for missing a day, the streak just restarts.

### The rules

1. Write the code yourself. Ask Claude for **hints**, not answers.
2. Commit at least once per day with a message like `Day 3: stat bars`.
3. When you finish a day, tell Claude in the project thread. Claude reviews your code, awards XP, and you update your Trainer Card.

## Repo layout

```
data/pokedex.json     39 Gen 3/4 Pokemon with types, base stats, abilities
lessons/              one file per week with the daily challenges
pokedex.py            your Week 1 code
TRAINER_CARD.md       your XP, level, badges and streak
```

## Running your code

```bash
python pokedex.py
```
