import json, random
from pokedex import find_pokemon, _normalize_input, _ask_for_pokemon

def _compare(num1, num2):
    if num1 > num2:
        return ">"
    elif num1 < num2:
        return "<"
    else:
        return "="

with open("data/pokedex.json", encoding="utf-8") as f:
    pokedex = json.load(f)

# Important data
stats_dict:dict = {
    "hp": "HP",
    "attack": "Attack",
    "defense": "Defense",
    "sp_attack": "Sp. Atk",
    "sp_defense": "Sp. Def",
    "speed": "Speed"
}
random_pokemon = random.choice(pokedex)

# BST sum helper
def _bst_sum(pokemon):
    bst_sum = sum(pokemon['base_stats'].values())
    return bst_sum


print("Who's that Pokemon?")
print(f"Type: {'/'.join(random_pokemon['types'])}   BST: {_bst_sum(random_pokemon)}")
print(random_pokemon['name'])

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