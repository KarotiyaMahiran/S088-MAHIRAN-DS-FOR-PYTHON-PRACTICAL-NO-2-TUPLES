
# QUESTION 1 - TUPLE OPERATIONS (POKEMON)


# a. Create a tuple with 5 different Pokemon
pokemon_tuple = ("PIKACHU", "CHARIZARD", "BULBASAUR", "BLASTOISE", "EEVEE")
print("Pokemon Tuple:", pokemon_tuple)

# b. Access first and last elements
print("First Pokemon:", pokemon_tuple[0])
print("Last Pokemon:", pokemon_tuple[-1])

# c. Slice tuple and print middle 3 elements
print("Middle 3 Pokemon:", pokemon_tuple[1:4])

# d. Concatenate two tuples
legendary_pokemon = ("MEWTWO", "LUGIA")
combined_tuple = pokemon_tuple + legendary_pokemon
print("Concatenated Tuple:", combined_tuple)

# e. Reverse a tuple using slicing
print("Reversed Tuple:", pokemon_tuple[::-1])

# f. Count occurrences of an element
pokemon_count = ("PIKACHU", "CHARIZARD", "PIKACHU", "EEVEE", "PIKACHU")
print("PIKACHU appears:", pokemon_count.count("PIKACHU"), "times")

# g. Find index of a specific element
print("Index of BULBASAUR:", pokemon_tuple.index("BULBASAUR"))

# h. Check if an element exists
search_pokemon = "CHARIZARD"
if search_pokemon in pokemon_tuple:
    print(search_pokemon, "exists in the tuple")
else:
    print(search_pokemon, "does not exist")

# i. Convert a list to a tuple
pokemon_list = ["SNORLAX", "GENGAR", "DRAGONITE"]
pokemon_tuple2 = tuple(pokemon_list)
print("Converted Tuple:", pokemon_tuple2)

# j. Sort a tuple of Pokemon codes
pokemon_codes = (25, 6, 1, 9, 133)
sorted_codes = tuple(sorted(pokemon_codes))
print("Sorted Pokemon Codes:", sorted_codes)

# k. Repeat a tuple 3 times
print("Repeated Tuple:", pokemon_tuple * 3)

# l. Check immutability of tuples
try:
    pokemon_tuple[0] = "RAICHU"
except TypeError as e:
    print("Tuple is immutable!")
    print("Error:", e)






# QUESTION 2 - LIST OPERATIONS (POKEMON)


# a. Find the largest Pokemon code
pokemon_codes = [25, 6, 1, 9, 133]
print("Largest Pokemon Code:", max(pokemon_codes))

# b. Remove duplicates from a list
pokemon_list = ["PIKACHU", "CHARIZARD", "PIKACHU", "EEVEE", "CHARIZARD"]
unique_pokemon = list(set(pokemon_list))
print("Without Duplicates:", unique_pokemon)

# c. Count how many even Pokemon codes are in a list
codes = [25, 6, 1, 9, 10, 14]
even_count = sum(1 for code in codes if code % 2 == 0)
print("Number of Even Codes:", even_count)

# d. Input 5 Pokemon codes and store them in a list
pokemon_codes_input = []

for i in range(5):
    code = int(input(f"Enter Pokemon Code {i+1}: "))
    pokemon_codes_input.append(code)

print("Pokemon Codes List:", pokemon_codes_input)

# e. Function to calculate average Pokemon code
def average_code(code_list):
    return sum(code_list) / len(code_list)

print("Average Pokemon Code:", average_code(codes))

# f. Convert a Pokemon name string into a list of characters
pokemon_name = "PIKACHU"
char_list = list(pokemon_name)
print("Character List:", char_list)

# g. Join all elements of a list into a single string
pokemon_names = ["PIKACHU", "CHARIZARD", "BULBASAUR"]
joined_names = " | ".join(pokemon_names)
print("Joined String:", joined_names)
