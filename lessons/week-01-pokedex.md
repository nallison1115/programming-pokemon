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

All your code this week goes in `pokedex.py`, one function per day (`day_1(pokedex)`, `day_2(pokedex)`, and so on). Each day builds on the one before.

**How each day is laid out:** every main challenge and every shiny bonus has the same three parts:

1. **The task**, as numbered steps.
2. **Sample output** built from the real data in `data/pokedex.json`, so you know what "done" looks like. Your spacing can differ, but the information should match.
3. **Hints**, folded up so you only see one if you click it. They go from a gentle nudge (Hint 1) to more specific (Hint 3), and none of them give you the answer. Try the task first, then open one hint at a time.

---

## Day 1 · Littleroot Town: Read the Pokedex

**Skills:** opening files, `json.load`, lists of dicts, indexing, f-strings, your first commit.

### Main challenge (100 XP)

1. Load `data/pokedex.json` into a variable called `pokedex`, then pass it to a function `day_1(pokedex)` that does steps 2 to 5.
2. Print how many Pokemon are in it: `The Pokedex has 39 entries.`
3. Print the **first** Pokemon's name and dex number: `#252 Treecko`
4. Print the **last** Pokemon's name and its types joined with a slash: `#487 Giratina (Ghost/Dragon)`
5. Loop over every Pokemon and print one line each, with the names lined up in a column.
6. Commit your work with the message `Day 1: read the Pokedex` and push it.

**Sample output:**

```
The Pokedex has 39 entries.
#252 Treecko
#487 Giratina (Ghost/Dragon)
#252 Treecko      Grass
#254 Sceptile     Grass
#255 Torchic      Fire
#257 Blaziken     Fire/Fighting
...
#487 Giratina     Ghost/Dragon
```

**Hints if you're stuck:**

<details><summary>Hint 1 · Loading the file</summary>

`with open("data/pokedex.json") as f:` then `json.load(f)`

</details>

<details><summary>Hint 2 · The last item</summary>

The last item of a list is `my_list[-1]`

</details>

<details><summary>Hint 3 · Joining types</summary>

`"/".join(["Fire", "Fighting"])` gives `"Fire/Fighting"`

</details>

<details><summary>Hint 4 · Lining up columns</summary>

In an f-string, `{name:<12}` pads a string to 12 characters

</details>

### ✨ Shiny bonus (+50 XP)

1. Print how many Pokemon there are from each generation.
2. Print which Pokemon has the highest base Speed, and what that Speed is.

**Sample output:**

```
Gen 3: 20 Pokemon
Gen 4: 19 Pokemon
Fastest: Weavile (125)
```

**Hints if you're stuck:**

<details><summary>Hint 1 · Counting</summary>

Counting is the same as "start at zero and add one each time something matches." Every Pokemon has a `generation` key you can check.

</details>

<details><summary>Hint 2 · Reaching into nested data</summary>

Speed lives one level down: first `base_stats`, then `speed`. Try printing just one Pokemon's speed before you look for the fastest.

</details>

<details><summary>Hint 3 · The biggest one</summary>

Python has a built-in that returns the largest item in a list. Like `sorted()`, it accepts `key=` so you can tell it *what* to compare.

</details>

---

## Day 2 · Route 101: Find a Pokemon

**Skills:** functions, `input()`, `return`, `None`, string methods.

### Main challenge (100 XP)

Write a function `day_2(pokedex)`, plus a helper it uses:

1. Write `find_pokemon(pokedex, name)`. It returns the matching Pokemon's dict, or `None` if there's no match.
2. The search should not care about capital letters, so `gardevoir`, `GARDEVOIR` and `Gardevoir` all find the same Pokemon.
3. In `day_2`, ask the user for a name with `input()` and pass it to `find_pokemon`.
4. If you get a Pokemon back, print an entry card: number and name, types, all six base stats, and abilities.
5. If you get `None` back, print `That Pokemon isn't in the Pokedex.`
6. Commit with the message `Day 2: find a Pokemon` and push it.

**Sample output:**

```
Which Pokemon? gardevoir

#282 Gardevoir
Type:       Psychic
HP:         68
Attack:     65
Defense:    65
Sp. Atk:    125
Sp. Def:    115
Speed:      80
Abilities:  Synchronize, Trace
```

And when there's no match:

```
Which Pokemon? Pikachu
That Pokemon isn't in the Pokedex.
```

Save the stat bars for Day 3.

**Hints if you're stuck:**

<details><summary>Hint 1 · Where to start</summary>

Build `find_pokemon` first and test it on its own before touching `input()`. Try `print(find_pokemon(pokedex, "Gardevoir"))` and `print(find_pokemon(pokedex, "Pikachu"))`. You already know how to loop over every Pokemon from Day 1.

</details>

<details><summary>Hint 2 · Ignoring capital letters</summary>

You can't make the user type the right capitals, but you *can* change both strings before you compare them. Look up the string methods `.lower()` and `.strip()`. What does `"  GarDEVoir ".lower()` give you?

</details>

<details><summary>Hint 3 · Returning nothing</summary>

`return` ends a function immediately, even in the middle of a loop. If the loop finishes without returning, the function hasn't found anything, so what should the line *after* the loop return? Then in `day_2`, `if result is None:` lets you choose which message to print.

</details>

### ✨ Shiny bonus (+50 XP)

1. Let the user search by dex number too, so typing `445` finds Garchomp.
2. Names should still work exactly as before.

**Sample output:**

```
Which Pokemon? 445

#445 Garchomp
Type:       Dragon/Ground
HP:         108
Attack:     130
Defense:    95
Sp. Atk:    80
Sp. Def:    85
Speed:      102
Abilities:  Sand Veil
```

**Hints if you're stuck:**

<details><summary>Hint 1 · What input() gives you</summary>

`input()` always returns a string, even when the user types digits. `dex_number` in the JSON is an integer. Is `"445" == 445`? Try it in the Python shell.

</details>

<details><summary>Hint 2 · Is it a number?</summary>

Strings have a method that tells you whether every character is a digit. Search "python string isdigit".

</details>

<details><summary>Hint 3 · Comparing the right things</summary>

Once you know the text is all digits, you have two choices: turn the text into an `int`, or turn each Pokemon's `dex_number` into a `str`. Either works, as long as both sides of `==` are the same type.

</details>

---

## Day 3 · Oldale Town: Stat Bars

**Skills:** dict iteration with `.items()`, `sum()`, string multiplication, helper functions.

### Main challenge (100 XP)

Write `day_3(pokedex)` that upgrades yesterday's entry card:

1. Write a helper `stat_bar(value)` that returns a bar of `█` characters, one block for every 10 points (so 80 gives 8 blocks, 125 gives 12).
2. Show each stat as its label, its number lined up on the right, and its bar.
3. Loop over the stats instead of writing six separate `print` lines. A dict that maps keys to labels (`"sp_attack"` → `"Sp. Atk"`) makes that easy.
4. Add a **Total** line with the base stat total (BST), the six stats added together.
5. Commit with the message `Day 3: stat bars` and push it.

**Sample output:**

```
Which Pokemon? blaziken

#257 Blaziken
Type:       Fire/Fighting
HP          80  ████████
Attack     120  ████████████
Defense     70  ███████
Sp. Atk    110  ███████████
Sp. Def     70  ███████
Speed       80  ████████
Total      530
Abilities:  Blaze
```

**Hints if you're stuck:**

<details><summary>Hint 1 · Building a bar</summary>

Python lets you multiply a string by a number. Try `"ab" * 3` in the shell. Then think about how to turn 80 into 8 without getting a decimal.

</details>

<details><summary>Hint 2 · Looping over a dict</summary>

`for key, value in some_dict.items():` gives you each key and its value together. Try it on one Pokemon's `base_stats` and just print the pairs first.

</details>

<details><summary>Hint 3 · Lining up numbers and adding them</summary>

Day 1 used `:<12` to pad text on the left side. A `>` instead of `<` pads the other way, which is how numbers usually line up. For the total, there's a built-in that adds up everything in a list, and `.values()` gives you a dict's values.

</details>

### ✨ Shiny bonus (+50 XP)

1. Mark the Pokemon's highest stat with a ⭐.
2. After the total, show where its BST ranks among all 39 Pokemon (1 is the highest).

**Sample output:**

```
Which Pokemon? gardevoir

#282 Gardevoir
Type:       Psychic
HP          68  ██████
Attack      65  ██████
Defense     65  ██████
Sp. Atk    125  ████████████ ⭐
Sp. Def    115  ███████████
Speed       80  ████████
Total      518  (rank 24 of 39)
Abilities:  Synchronize, Trace
```

**Hints if you're stuck:**

<details><summary>Hint 1 · Finding the top stat</summary>

You used a built-in with `key=` to find the fastest Pokemon on Day 1. The same built-in works on a dict's keys. What should `key=` look up for each one?

</details>

<details><summary>Hint 2 · Getting every total</summary>

To rank one total you need all 39 totals. Build a list of them first, then print it to check it looks right.

</details>

<details><summary>Hint 3 · Turning a list into a rank</summary>

If that list were sorted from highest to lowest, the Pokemon's rank would be closely related to its position in the list. Lists have a method that tells you the position of a value. Watch out for an off-by-one.

</details>

---

## Day 4 · Route 102: Filter by Type

**Skills:** list comprehensions, `sorted()` with `key=`, `lambda`.

### Main challenge (100 XP)

Write `day_4(pokedex)` plus two helpers:

1. `pokemon_of_type(pokedex, type_name)` returns a list of every Pokemon that has that type (as either of its types).
2. `top_by_stat(pokedex, stat, n)` returns the top `n` Pokemon for one stat, highest first.
3. In `day_4`, print the 5 fastest Pokemon with their Speed, then the names of all Dragon types.
4. Commit with the message `Day 4: filter by type` and push it.

**Sample output:**

```
Top 5 by speed:
1. Weavile    125
2. Sceptile   120
3. Infernape  108
4. Manectric  105
5. Garchomp   102

Dragon types (8): Flygon, Altaria, Salamence, Rayquaza, Garchomp, Dialga, Palkia, Giratina
```

**Hints if you're stuck:**

<details><summary>Hint 1 · Checking a type</summary>

`types` is a list, so you can ask whether a string is *in* it. Try `"Dragon" in ["Ground", "Dragon"]` in the shell.

</details>

<details><summary>Hint 2 · Comprehensions and sorting</summary>

A list comprehension builds a new list from an old one with a filter: `[x for x in things if <condition>]`. For the top `n`, `sorted()` takes `key=` and `reverse=True`, and you've already written a `lambda` for speed.

</details>

<details><summary>Hint 3 · Keeping only n</summary>

Once the list is sorted, a slice gives you the first `n` items. For numbering the lines, look up `enumerate()` and its `start` argument.

</details>

### ✨ Shiny bonus (+50 XP)

1. Write `type_counts(pokedex)` that returns a dict of how many Pokemon have each type, like `{"Dragon": 8, "Water": 7, ...}`. Dual-type Pokemon count once for each type.
2. Print the counts from most to least common.

**Sample output:**

```
Dragon    8
Water     7
Grass     6
Ground    6
Steel     5
Flying    5
Fire      4
Fighting  4
Dark      4
Ghost     3
Electric  3
Psychic   2
Normal    2
Ice       2
Rock      1
Poison    1
```

Types that tie can come out in any order.

**Hints if you're stuck:**

<details><summary>Hint 1 · A loop inside a loop</summary>

Each Pokemon has a list of types, so you need to loop over the Pokemon and then over each one's types.

</details>

<details><summary>Hint 2 · Counting with a dict</summary>

The first time you see a type it isn't in the dict yet, so `counts[t] += 1` would crash. Check with `in` first, or look up what `counts.get(t, 0)` returns.

</details>

<details><summary>Hint 3 · Sorting a dict</summary>

`.items()` gives you `(type, count)` pairs. `sorted()` can sort those pairs if `key=` tells it which half of the pair to look at.

</details>

---

## Day 5 · Petalburg Woods: The Menu Loop

**Skills:** `while` loops, `break`, input validation, organising code into functions.

### Main challenge (100 XP)

Write `day_5(pokedex)`, a menu that keeps running until the user quits:

1. Show the menu and ask for a choice.
2. Options 1 to 3 call the code you already wrote on Days 2 to 4. Option 3 asks which stat to rank by.
3. Option 4 prints a goodbye and ends the loop.
4. Bad input (like `7` or `banana`) prints a friendly message and shows the menu again. It should never crash.
5. Commit with the message `Day 5: menu loop` and push it.

**Sample output:**

```
=== POKEDEX ===
1. Look up a Pokemon
2. List Pokemon by type
3. Top 5 by stat
4. Quit
> 2
Which type? ice
Ice types (2): Weavile, Mamoswine

=== POKEDEX ===
1. Look up a Pokemon
2. List Pokemon by type
3. Top 5 by stat
4. Quit
> banana
Please pick a number from 1 to 4.

=== POKEDEX ===
1. Look up a Pokemon
2. List Pokemon by type
3. Top 5 by stat
4. Quit
> 4
Smell ya later!
```

**Hints if you're stuck:**

<details><summary>Hint 1 · A loop that doesn't stop on its own</summary>

`while True:` runs forever until something inside it says `break`. Which menu option should do that?

</details>

<details><summary>Hint 2 · Avoiding crashes</summary>

If you never turn the choice into an `int`, `banana` can't crash anything. Compare it to the strings `"1"`, `"2"` and so on, and let a final `else` catch everything else.

</details>

<details><summary>Hint 3 · Typing "ice" instead of "Ice"</summary>

The types in the JSON are capitalized. You solved the same problem for names on Day 2. Python also has a string method that capitalizes just the first letter.

</details>

### ✨ Shiny bonus (+50 XP)

1. Add a `main()` function that loads the Pokedex and starts the menu.
2. Call it from behind an `if __name__ == "__main__":` guard at the bottom of the file.
3. Write a comment explaining, in your own words, why the guard is there.

**Sample output:**

Running `python pokedex.py` looks exactly like the main challenge. The difference shows up when another file imports yours:

```
$ python -c "import pokedex"
$
```

Nothing prints and no menu appears, because the guard stops `main()` from running on import.

**Hints if you're stuck:**

<details><summary>Hint 1 · What is __name__?</summary>

Add `print(__name__)` at the top of `pokedex.py`. Run it with `python pokedex.py`, then run `python -c "import pokedex"`. What's different?

</details>

<details><summary>Hint 2 · What moves into main()</summary>

Anything that *does* something when the file runs (loading the JSON, starting the menu) belongs in `main()`. Function definitions stay at the top level.

</details>

<details><summary>Hint 3 · Why it matters</summary>

Next week a test file will `import pokedex` to check your functions. Think about what would happen to that test if importing the file started an endless menu loop waiting for input.

</details>

---

## Day 6 · Route 104: Head-to-Head

**Skills:** working with two dicts at once, comparison logic.

### Main challenge (100 XP)

Write `day_6(pokedex)` and add it to the menu as a new option:

1. Ask for two Pokemon and look each one up with `find_pokemon`.
2. Print their stats side by side, with `>`, `<` or `=` between them showing which one wins each stat.
3. Finish with a Total line comparing their BSTs.
4. If either name isn't found, print the not-found message and go back to the menu.
5. Commit with the message `Day 6: head-to-head` and push it.

**Sample output:**

```
First Pokemon? swampert
Second Pokemon? empoleon

           Swampert   Empoleon
HP              100 > 84
Attack          110 > 86
Defense          90 > 88
Sp. Atk          85 < 111
Sp. Def          90 < 101
Speed            60 = 60
Total           535 > 530
```

**Hints if you're stuck:**

<details><summary>Hint 1 · Same keys, two dicts</summary>

Both Pokemon have the same six stat keys. If you loop over one Pokemon's stat keys, you can use each key to look up the value in *both* dicts.

</details>

<details><summary>Hint 2 · Picking the symbol</summary>

Write a tiny helper that takes two numbers and returns `">"`, `"<"` or `"="`. An `if`/`elif`/`else` is all it needs, and you can reuse it for the Total line.

</details>

<details><summary>Hint 3 · Lining it up</summary>

Treat each row as columns: label padded left, first number padded right, symbol, second number. Get one row looking right, then copy the same widths into the header line.

</details>

### ✨ Shiny bonus (+50 XP)

1. Add a "Who's that Pokemon?" menu option using the `random` module.
2. Pick a random Pokemon and show only its types and BST.
3. Let the user guess the name, with 3 tries. Guesses ignore capital letters.
4. Say whether they got it, and reveal the answer if they didn't.

**Sample output:**

```
Who's that Pokemon?
Type: Water/Ground   BST: 535
Guess 1 of 3: mudkip
Nope!
Guess 2 of 3: Swampert
It's Swampert! 🎉
```

Your Pokemon will be different each run, because it's random.

**Hints if you're stuck:**

<details><summary>Hint 1 · Picking at random</summary>

The `random` module has a function that picks one item from a list. Search "python random choice".

</details>

<details><summary>Hint 2 · Exactly 3 tries</summary>

A `for` loop over `range(1, 4)` gives you the guess number for free. `break` gets you out early on a correct guess.

</details>

<details><summary>Hint 3 · Knowing if they ran out</summary>

After the loop you need to know whether they won or used up all 3 tries. A variable like `guessed = False` that you flip to `True` on a correct guess does the job. (Curious? Python loops also have a lesser-known `else:` clause.)

</details>

---

## Day 7 · 🏟️ Gym Battle: The Full Pokedex (300 XP + 🔍 Pokedex Badge)

**Skills:** refactoring, docstrings, writing docs, code review.

### Main challenge (300 XP)

Put the whole week together and clean it up:

1. Every feature from Days 1 to 6 works from the menu.
2. No function is longer than about 25 lines. Split big ones up.
3. Every function has a one-line docstring.
4. Add a **Usage** section to the README showing an example session.
5. Review the code with Claude. Fix anything Claude flags before claiming the badge.
6. Commit with the message `Day 7: Gym Battle` and push it.

**Sample output** (one run of the finished Pokedex; your menu wording can differ):

```
=== POKEDEX ===
1. Look up a Pokemon
2. List Pokemon by type
3. Top 5 by stat
4. Compare two Pokemon
5. Who's that Pokemon?
6. Quit
> 1
Which Pokemon? 330

#330 Flygon
Type:       Ground/Dragon
HP          80  ████████
Attack     100  ██████████
Defense     80  ████████
Sp. Atk     80  ████████
Sp. Def     80  ████████
Speed      100  ██████████
Total      520
Abilities:  Levitate

=== POKEDEX ===
...
> 6
Smell ya later!
```

**Hints if you're stuck:**

<details><summary>Hint 1 · Finding the long functions</summary>

VS Code shows line numbers in the margin, and you can fold a function with the arrow next to its `def` line. Any function you can't see on one screen is a candidate to split.

</details>

<details><summary>Hint 2 · Where to split</summary>

Look for blocks you could describe in a few words, like "print the card header" or "ask for a stat name." A block with its own comment above it is often a function waiting to happen.

</details>

<details><summary>Hint 3 · Docstrings</summary>

A docstring is a string on the very first line inside a function: `"""Return the Pokemon matching name, or None."""`. Start it with a verb and say what the function gives back. Try `help(find_pokemon)` in the shell afterwards to see it.

</details>

### ✨ Shiny bonus (+50 XP)

1. Add a "Build a team" menu option. The user picks up to 6 Pokemon, one at a time, and can stop early by pressing Enter on an empty line.
2. Skip names that aren't in the Pokedex, with a message.
3. Print the team, the set of types it covers, and its average for each stat (one decimal place).

**Sample output:**

```
Add a Pokemon (blank to finish): swampert
Add a Pokemon (blank to finish): gardevoir
Add a Pokemon (blank to finish): pikachu
That Pokemon isn't in the Pokedex.
Add a Pokemon (blank to finish): garchomp
Add a Pokemon (blank to finish):

Your team: Swampert, Gardevoir, Garchomp
Types covered: Dragon, Ground, Psychic, Water
Average stats:
HP          92.0
Attack     101.7
Defense     83.3
Sp. Atk     96.7
Sp. Def     96.7
Speed       80.7
```

**Hints if you're stuck:**

<details><summary>Hint 1 · Stopping two ways</summary>

The loop should end when the team has 6 members *or* the user enters nothing. An empty string counts as `False` in an `if`, so `if not name:` checks for a blank line.

</details>

<details><summary>Hint 2 · No duplicate types</summary>

Swampert and Garchomp are both Ground, but Ground should only be listed once. Python has a collection type that automatically ignores duplicates. Search "python set".

</details>

<details><summary>Hint 3 · Averages</summary>

An average is the total divided by how many. You've already used the built-in that adds things up. In an f-string, `:.1f` rounds a number to one decimal place.

</details>

Next week your Pokemon come to life as Python classes and start learning moves. ⚔️
