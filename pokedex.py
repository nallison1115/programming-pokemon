"""Week 1: Command line Pokedex.

Run with:  python pokedex.py
See lessons/week-01-pokedex.md for today's challenge.
"""

import json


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
    def find_pokemon(pokedex, name):
            for i in pokedex:
                if i['name'].lower() == name.lower().strip():
                    return i
            return None

    search_name = input("Name of Pokemon: ")
    results = find_pokemon(pokedex, search_name)

    if results == None:
        print("That Pokemon is not in the Pokedex.")
    elif results is not None and len(results) > 0:
        print(f"#{results['dex_number']} {results['name']}")
        print(f"{'Type:':<12} {'/'.join(results['types'])}")
        print(f"{'HP:':<12} {results['base_stats']['hp']}")
        print(f"{'Attack:':<12} {results['base_stats']['attack']}")
        print(f"{'Defense:':<12} {results['base_stats']['defense']}")
        print(f"{'Sp. Atk:':<12} {results['base_stats']['sp_attack']}")
        print(f"{'Sp. Def:':<12} {results['base_stats']['sp_defense']}")
        print(f"{'Speed:':<12} {results['base_stats']['speed']}")
        print(f"{'Abilities:':<12} {', '.join(results['abilities'])}")

# Import json data into variable
with open('data/pokedex.json', 'r', encoding='utf-8') as file:
    pokedex = json.load(file)

day_2(pokedex)