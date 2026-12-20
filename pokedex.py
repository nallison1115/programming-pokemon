"""Week 1: Command line Pokedex.

Run with:  python pokedex.py
See lessons/week-01-pokedex.md for today's challenge.
"""

import json, random


# Functions
def find_pokemon(pokedex, name=None, dex_id=None):
    if name is not None:
        for i in pokedex:
            if i['name'].lower() == name.lower().strip():
                return i
    elif dex_id is not None:
        for i in pokedex:
            if i['dex_number'] == dex_id:
                return i
    return None

def bst_ranking(pokedex):
    bst_all = {}
    for i in pokedex:
        bst_all[i['name']] = sum(i['base_stats'].values())
        sorted_data = dict(sorted(bst_all.items(), key=lambda item: (-item[1], item[0])))
        bst_list = list(sorted_data.keys())
    return bst_list

# Who's that Pokemon guesser game
def whos_that_pokemon(pokedex):
    random_pokemon = random.choice(pokedex)
    print("Who's that Pokemon?")
    print(f"Type: {'/'.join(random_pokemon['types'])}   BST: {_bst_sum(random_pokemon)}")

    guess_number = 1
    while guess_number <= 3:
        guess_attempt = input(f"Guess {guess_number} of 3: ")

        if guess_attempt.strip().lower() == random_pokemon['name'].lower():
            print(f"It's {random_pokemon['name']}! 🎉")
            break
        else:
            print("Nope!")
            guess_number = guess_number + 1

    else:
        print(f"Out of guesses ☹️. It was {random_pokemon['name']}.")

# Helper to convert normalize input and convert to int if digits
def _normalize_input(input):
    if input.strip().isdigit():
        return int(input)
    else:
        return input.lower().strip()
    return None

# Day 6 find a pokemon refactored day 3
def _ask_for_pokemon(pokedex, prompt):
    pokemon_input = input(prompt)
    normal_search_input = _normalize_input(pokemon_input)

    if type(normal_search_input) is int:
        result = find_pokemon(pokedex, dex_id=normal_search_input)
    else:
        result = find_pokemon(pokedex, name=normal_search_input)

    return result

# Create stat bar
def _stat_bar(value):
    return "\u2588" * (value // 10)

# Return a star if the highest value beside a stat bar
def _is_highest_stat(value, highest_value):
    if value == highest_value:
        return "\u2b50"
    return ""

# Helper that returns >, <, or =
def _compare(num1, num2):
    if num1 > num2:
        return ">"
    elif num1 < num2:
        return "<"
    else:
        return "="

# BST sum helper
def _bst_sum(pokemon):
    bst_sum = sum(pokemon['base_stats'].values())
    return bst_sum

# Return list of pokemon based on their type
def pokemon_of_type(pokedex, type_name):
    results = [n for n in pokedex if type_name in n['types']]
    return results

# Returns the top n of pokemon based on a specific stat
def top_by_stat(pokedex, stat, n):

    p_stat = sorted(pokedex, key=lambda x: x['base_stats'][stat], reverse=True)[:n]
    return p_stat

# Shiny day 4, return count of types sorted
def type_counts(pokedex):
    # Create set of types
    t_set = set()
    t_list = list()
    t_dict = dict()

    for i in pokedex:
        for t in i['types']:
            t_set.add(t)

    # Propogate t_list first
    for i in pokedex:
        for x in i['types']:
            t_list.append(x)

    for ts in t_set:
        t_dict[ts] = t_list.count(ts)

    return t_dict

# Important data
stats_dict:dict = {
    "hp": "HP",
    "attack": "Attack",
    "defense": "Defense",
    "sp_attack": "Sp. Atk",
    "sp_defense": "Sp. Def",
    "speed": "Speed"
}

# Menu Text day_5
menu_text = """
=== POKEDEX ===
1. Look up a Pokemon
2. List Pokemon by type
3. Top 5 by stat
4. Head-to-Head
5. Who's that Pokemon?
6. Quit
"""

# Menu input check
menu_input = ['1','2','3','4','5', '6']


# Day 1 starts here. Write your code below.
def day_1(pokedex):
    # Print a count of the pokedex variable
    print(f"The Pokedex has {len(pokedex)} entries.")

    # Select the first pokemon in the variable
    print(f"#{pokedex[0]['dex_number']} {pokedex[0]['name']}")

    # Select the last pokemon in the variable and print typing
    print(f"#{pokedex[-1]['dex_number']} {pokedex[-1]['name']} ({'/'.join(pokedex[-1]['types'])})")

    # Loop over every pokemon
    for i in pokedex:
        print(f"#{i['dex_number']:<4} {i['name']:<10} ({'/'.join(i['types'])})")

    # Day 1 shiny
    # Count of Pokemon per Gen
    gen3 = list()
    gen4 = list()

    for i in pokedex:
        if i.get('generation') == 3:
            gen3.append(i)
        elif i.get('generation') == 4:
            gen4.append(i)

    print(f"Gen 3: {len(gen3)} Pokemon")
    print(f"Gen 4: {len(gen4)} Pokemon")

    # Find the fast Pokemon
    fastest = max(pokedex, key=lambda p: p['base_stats']['speed'])
    print(f"Fastest: {fastest['name']} ({fastest['base_stats']['speed']})")

# Day 2
def day_2(pokedex):
    search_input = input("Which Pokemon? ")

    if search_input.strip().isdigit():
        result = find_pokemon(pokedex, dex_id=int(search_input))
    else:
        result = find_pokemon(pokedex, name=search_input)

    if result is None:
        print("That Pokemon isn't in the Pokedex.")
    else:
        print()
        print(f"#{result['dex_number']} {result['name']}")
        print(f"{'Type:':<12} {'/'.join(result['types'])}")
        print(f"{'HP:':<12} {result['base_stats']['hp']}")
        print(f"{'Attack:':<12} {result['base_stats']['attack']}")
        print(f"{'Defense:':<12} {result['base_stats']['defense']}")
        print(f"{'Sp. Atk:':<12} {result['base_stats']['sp_attack']}")
        print(f"{'Sp. Def:':<12} {result['base_stats']['sp_defense']}")
        print(f"{'Speed:':<12} {result['base_stats']['speed']}")
        print(f"{'Abilities:':<12} {', '.join(result['abilities'])}")

# Day 3
def day_3(pokedex):
    bst = []
    result = _ask_for_pokemon(pokedex,"Which Pokemon? ")

    if result is None:
        print("That Pokemon isn't in the Pokedex.")
    else:
        # Find highest base stat
        highest_stat = max(result['base_stats'], key=result['base_stats'].get)

        # Get bst ranking
        bst_rank = bst_ranking(pokedex)
        print()
        print(f"#{result['dex_number']} {result['name']}")
        print(f"{'Type:':<12}{'/'.join(result['types'])}")
        for k,v in stats_dict.items():
            print(f"{v:<12}{result['base_stats'][k]:<5}{_stat_bar(result['base_stats'][k])}{_is_highest_stat(k, highest_value=highest_stat)}")
            bst.append(int(result['base_stats'][k]))
        print(f"{'Total:':<12}{sum(bst)} (rank {bst_rank.index(result['name'])+1} of {len(bst_rank)})")
        print(f"{'Abilities:':<12}{', '.join(result['abilities'])}")

# Day 4
def day_4(pokedex):
    p_stat = 'speed'
    p_count = 5
    p_stats_sorted = top_by_stat(pokedex, p_stat, p_count)
    print(f"Top {p_count} by {stats_dict[p_stat]}:")
    for r, x in enumerate(p_stats_sorted, start=1):
        print(f"{r}{'.':<3}{x['name']:<12}{x['base_stats'][p_stat]}")

    user_type_name = "Dragon"
    p = pokemon_of_type(pokedex, user_type_name)
    p_names = [x["name"] for x in p]
    print()
    print(f"{user_type_name} types ({len(p)}): {', '.join(p_names)}")

    t_count = type_counts(pokedex)
    sorted_type = dict(sorted(t_count.items(), key=lambda item: item[1], reverse=True))
    print()
    for k,v in sorted_type.items():
        print(f"{k:<12}{v}")

# Day 5
def day_5(pokedex):
    loop_check = True
    
    while loop_check is True:
        print(menu_text)
        menu_choice = input()

        if menu_choice not in menu_input:
            print(f"Please pick a number from 1 to 6.")
            continue

        match menu_choice:
            case "1":
                day_3(pokedex)
            case "2":
                type_input = input("Which type? ").strip().capitalize()
                p = pokemon_of_type(pokedex, type_input)
                if p:
                    p_names = [x["name"] for x in p]
                    print()
                    print(f"{type_input} types ({len(p)}): {', '.join(p_names)}")
                else:
                    print(f"No {type_input} types in the Pokedex.")
            case "3":
                p_stat = input("Which stat? ").strip().lower()
                matches = [k for k, v in stats_dict.items() if p_stat == k or p_stat == v.lower()]
                if not matches:
                    print(f"I don't know that stat. Try one of: {', '.join(stats_dict.values())}")
                else:
                    p_stat = matches[0]
                    p_count = 5
                    p_stats_sorted = top_by_stat(pokedex, p_stat, p_count)
                    print()
                    print(f"Top {p_count} by {stats_dict[p_stat]}:")
                    for r, x in enumerate(p_stats_sorted, start=1):
                        print(f"{r}{'.':<3}{x['name']:<12}{x['base_stats'][p_stat]}")
            case "4":
                day_6(pokedex)
            case "5":
                whos_that_pokemon(pokedex)
            case "6":
                print("Smell ya later!")
                loop_check = False

# Day 6
def day_6(pokedex):
    first = _ask_for_pokemon(pokedex,"First Pokemon: ")
    second = _ask_for_pokemon(pokedex,"Second Pokemon: ")
    first_bst = []
    second_bst = []

    if first is None or second is None:
        print("A Pokemon wasn't in the Pokedex.")
        return

    # Build your header column first
    print(f"{'':<8}{first['name']:>12}{'':^3}{second['name']:<12}")

    # Start looping through the stats dict and picking out those stats
    for k,v in stats_dict.items():
        first_stat = first['base_stats'][k]
        second_stat = second['base_stats'][k]
        symbol = _compare(first_stat, second_stat)
        first_bst.append(int(first_stat))
        second_bst.append(int(second_stat))

        print(f"{v:<8}{first_stat:>12}{symbol:^3}{second_stat:<12}")

    first_sum = sum(first_bst)
    second_sum = sum(second_bst)

    symbol = _compare(first_sum, second_sum)
    print(f"{'Total':<8}{first_sum:>12}{symbol:^3}{second_sum:<12}")

# Main function. Without this guard, the script would execute and wait for input if the script was imported into another script.
def main():
    # Import json data into variable
    with open('data/pokedex.json', 'r', encoding='utf-8') as file:
        pokedex = json.load(file)
    day_5(pokedex)

if __name__ == "__main__":
    main()
