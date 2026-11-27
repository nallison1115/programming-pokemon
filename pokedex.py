"""Week 1: Command line Pokedex.

Run with:  python pokedex.py
See lessons/week-01-pokedex.md for today's challenge.
"""

import json


# Day 1 starts here. Write your code below.
# Store json file data as variable and print
with open('data/pokedex.json', 'r', encoding='utf-8') as file:
    pokedex = json.load(file)

#print(pokedex)

# Print a count of the pokedex variable
print(f"The Pokedex has {len(pokedex)} entries.")

# Select the first pokemon in the variable
print(f"#{pokedex[0]['dex_number']} {pokedex[0]['name']}")

# Select the last pokemon in the variable and print typing
print(f"#{pokedex[-1]['dex_number']} {pokedex[-1]['name']} ({'/'.join(pokedex[-1]['types'])})")

# Loop over every pokemon
for i in pokedex:
    print(f"#{i['dex_number']:<4} {i['name']:<10} ({'/'.join(i['types'])})")
