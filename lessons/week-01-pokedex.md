# Week 1: 🔍 Pokedex Badge

**Goal for the week:** a command line Pokedex. You type a Pokemon's name and it shows its number, types, base stats and abilities, plus a few ways to search and compare.

**Your data:** `data/pokedex.json` holds 39 Gen 3/4 Pokemon. Each entry looks like this:

```json
{
  "name": "Blaziken",
  "dex_number": 257,
  "generation": 3,
  "types": ["Fire", "Fighting"],
  "base_stats": {"hp": 80, "attack": 120, "defense": 70, "sp_attack": 110, "sp_defense": 70, "speed": 80},
  "abilities": ["Blaze"]
}
```

Open it in VS Code and look around before you start. Notice it's a **list** of **dictionaries**, and some values (`types`, `base_stats`) are themselves lists or dicts.

All your code this week goes in `pokedex.py`. Each day builds on the one before.

---

## Day 1 · Littleroot Town: Read the Pokedex

**Skills:** opening files, `json.load`, lists of dicts, indexing, f-strings, your first commit.

### Main challenge (100 XP)

1. Load `data/pokedex.json` into a variable called `pokedex`.
2. Print how many Pokemon are in it: `The Pokedex has 39 entries.`
3. Print the **first** Pokemon's name and dex number: `#252 Treecko`
4. Print the **last** Pokemon's name and its types joined with a slash: `#487 Giratina (Ghost/Dragon)`
5. Loop over every Pokemon and print one line each in this format:

   ```
   #252 Treecko      Grass
   #257 Blaziken     Fire/Fighting
   ...
   ```

   Try to get the names lined up in a column.
6. Commit your work with the message `Day 1: read the Pokedex` and push it.

**Hints if you're stuck:**
- `with open("data/pokedex.json") as f:` then `json.load(f)`
- The last item of a list is `my_list[-1]`
- `"/".join(["Fire", "Fighting"])` gives `"Fire/Fighting"`
- In an f-string, `{name:<12}` pads a string to 12 characters

### ✨ Shiny bonus (+50 XP)

Print a summary of how many Pokemon there are from each generation, and which Pokemon has the highest base Speed:

```
Gen 3: 20 Pokemon
Gen 4: 19 Pokemon
Fastest: Weavile (125)
```

---

## Day 2 · Route 101: Find a Pokemon

**Skills:** functions, `input()`, `return`, `None`, string methods.

**Main (100 XP):** Write a function `find_pokemon(pokedex, name)` that returns the matching dict, or `None` if there's no match. Ask the user for a name with `input()` and print a full entry card (number, types, every base stat, abilities). The search should not care about capital letters, so `gardevoir`, `GARDEVOIR` and `Gardevoir` all work. If nothing matches, print `That Pokemon isn't in the Pokedex.`

**✨ Shiny (+50 XP):** Also let the user search by dex number, so `445` finds Garchomp.

---

## Day 3 · Oldale Town: Stat Bars

**Skills:** dict iteration with `.items()`, `sum()`, string multiplication, helper functions.

**Main (100 XP):** Upgrade the entry card so each stat shows a text bar, plus a base stat total (BST) at the bottom:

```
HP          80  ████████
Attack     120  ████████████
...
Total      530
```

Put the bar drawing in its own function, `stat_bar(value)`.

**✨ Shiny (+50 XP):** Make the stat labels look nice (`sp_attack` shows as `Sp. Atk`) using a dictionary that maps keys to labels, and mark the Pokemon's highest stat with a ⭐.

---

## Day 4 · Route 102: Filter by Type

**Skills:** list comprehensions, `sorted()` with `key=`, `lambda`.

**Main (100 XP):** Write `pokemon_of_type(pokedex, type_name)` that returns every Pokemon with that type. Then write `top_by_stat(pokedex, stat, n)` that returns the top `n` Pokemon for a stat. Print the 5 fastest Pokemon and all Dragon types.

**✨ Shiny (+50 XP):** Write `type_counts(pokedex)` that returns a dict like `{"Dragon": 8, "Water": 7, ...}` and print it sorted from most to least common.

---

## Day 5 · Petalburg Woods: The Menu Loop

**Skills:** `while` loops, `break`, input validation, organising code into functions.

**Main (100 XP):** Wrap everything in a menu that keeps running until the user quits:

```
=== POKEDEX ===
1. Look up a Pokemon
2. List Pokemon by type
3. Top 5 by stat
4. Quit
>
```

Bad input (like `7` or `banana`) should print a friendly message and show the menu again, not crash.

**✨ Shiny (+50 XP):** Add a `main()` function and the `if __name__ == "__main__":` guard, and explain in a comment why it's there.

---

## Day 6 · Route 104: Head-to-Head

**Skills:** working with two dicts at once, `zip`, comparison logic.

**Main (100 XP):** Add a menu option to compare two Pokemon side by side, stat by stat, showing which one wins each stat and who has the higher total:

```
            Swampert   Empoleon
HP             100  <    84
Attack         110  >    86
...
```

**✨ Shiny (+50 XP):** Add a `random_pokemon()` option using the `random` module ("Who's that Pokemon?"): show only the types and BST, and let the user guess the name in 3 tries.

---

## Day 7 · 🏟️ Gym Battle: The Full Pokedex (300 XP + 🔍 Pokedex Badge)

Put the whole week together and clean it up:

1. Every feature from Days 1 to 6 works from the menu.
2. No function is longer than about 25 lines. Split big ones up.
3. Every function has a one-line docstring.
4. Add a **Usage** section to the README showing an example session.
5. Review the code with Claude. Fix anything Claude flags before claiming the badge.

**✨ Shiny (+50 XP):** Add a "Build a team" option: the user picks up to 6 Pokemon, and the program prints the team's combined types and average stats.

Next week your Pokemon come to life as Python classes and start learning moves. ⚔️
